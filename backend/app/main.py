from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from dotenv import load_dotenv
import os
from .database import Base, engine, get_db
from .models import Email, Task, AgentLog
from .schemas import EmailOut, TaskOut, TaskStatusUpdate, AnalyzeRequest, AnalysisOut
from .services.sample_data import seed_emails
from .services.ai_service import analyze_email, make_reply
from .agents.workflow import run_agent_workflow

load_dotenv()
Base.metadata.create_all(bind=engine)
app = FastAPI(title="ActionIQ API", version="1.0.0", description="Agentic AI email productivity API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://10.187.194.162:5173",
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    db = next(get_db())
    try: seed_emails(db)
    finally: db.close()

@app.get("/")
def root(): return {"message":"ActionIQ API is running","docs":"/docs"}

@app.get("/api/health")
def health(): return {"status":"ok","app":"ActionIQ"}

@app.get("/api/emails", response_model=list[EmailOut])
def get_emails(db:Session=Depends(get_db)):
    return db.query(Email).order_by(Email.received_at.desc()).all()

@app.get("/api/tasks", response_model=list[TaskOut])
def get_tasks(db:Session=Depends(get_db)):
    return db.query(Task).order_by(Task.created_at.desc()).all()

@app.post("/api/analyze", response_model=AnalysisOut)
def analyze(request:AnalyzeRequest, db:Session=Depends(get_db)):
    email = db.query(Email).filter(Email.id==request.email_id).first()
    if not email: raise HTTPException(status_code=404, detail="Email not found")
    result, steps, workflow = run_agent_workflow(email.subject,email.body,lambda s,b:analyze_email(s,b,request.use_ai))
    email.category, email.summary, email.is_read = result["category"], result["summary"], True
    extracted=[]
    for item in result.get("tasks",[]):
        task=Task(email_id=email.id,title=str(item.get("title","Review email action"))[:500],deadline=str(item.get("deadline","Not specified")),priority=str(item.get("priority","Medium")).capitalize(),reason=str(item.get("reason","Extracted from email")))
        db.add(task)
        extracted.append({"title":task.title,"deadline":task.deadline,"priority":task.priority,"reason":task.reason})
    db.add(AgentLog(action="Email analyzed",detail=f"Email #{email.id}; {workflow}; steps: {', '.join(steps)}"))
    db.commit()
    return AnalysisOut(email_id=email.id,category=email.category,summary=email.summary,extracted_tasks=extracted,reply_draft=make_reply(email.subject,email.body),mode=result.get("mode",workflow))

@app.patch("/api/tasks/{task_id}")
def update_task(task_id:int, update:TaskStatusUpdate, db:Session=Depends(get_db)):
    if update.status not in ["Pending","Completed"]: raise HTTPException(status_code=400,detail="Status must be Pending or Completed")
    task=db.query(Task).filter(Task.id==task_id).first()
    if not task: raise HTTPException(status_code=404,detail="Task not found")
    task.status=update.status
    db.add(AgentLog(action="Task status updated",detail=f"Task #{task.id} marked {task.status}"))
    db.commit()
    return {"message":"Task updated","id":task.id,"status":task.status}

@app.get("/api/logs")
def get_logs(db:Session=Depends(get_db)):
    return [{"id":x.id,"action":x.action,"detail":x.detail,"created_at":x.created_at} for x in db.query(AgentLog).order_by(AgentLog.created_at.desc()).limit(50).all()]

@app.post("/api/demo/reset")
def reset_demo(db:Session=Depends(get_db)):
    db.query(Task).delete(); db.query(AgentLog).delete(); db.query(Email).delete(); db.commit(); seed_emails(db)
    return {"message":"Demo data reset"}
