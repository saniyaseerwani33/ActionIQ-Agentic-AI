from datetime import datetime, timezone, timedelta
from sqlalchemy.orm import Session
from ..models import Email

SAMPLES = [
 {"sender":"project.guide@university.edu","subject":"Project review presentation - Thursday","body":"Hello, please prepare the updated project report and presentation slides before Thursday. Include the architecture diagram, current implementation status, and testing results. Share the files with me for review.","category":"Academic"},
 {"sender":"hr@northstartech.example","subject":"Interview availability confirmation","body":"Thank you for applying. Please confirm your availability for a technical interview next Monday at 11 AM. Also share your latest resume before the interview.","category":"Career"},
 {"sender":"teammate@project.example","subject":"Can we schedule a quick sync?","body":"Could we meet Friday at 2 PM to discuss the API integration? Please let me know if that time works and review the API documentation beforehand.","category":"Meeting"},
 {"sender":"newsletter@updates.example","subject":"This week's product updates","body":"Here are the latest product updates and announcements. Read the release notes whenever you have time. No response is required.","category":"Newsletter"},
 {"sender":"accounts@vendor.example","subject":"Invoice payment reminder","body":"This is a reminder that invoice INV-2048 is due tomorrow. Please arrange payment or contact our billing team if you have questions.","category":"Finance"}
]

def seed_emails(db: Session):
    if db.query(Email).count():
        return
    now = datetime.now(timezone.utc)
    for i, item in enumerate(SAMPLES):
        db.add(Email(**item, received_at=now-timedelta(hours=i*3), summary="Not analyzed yet.", is_read=False))
    db.commit()
