# PROJECT SYNOPSIS

## Title
**ActionIQ – An Agentic AI-Based Intelligent Email Management and Task Automation System**

**Domain:** Generative Artificial Intelligence  
**Subdomain:** Agentic AI, Natural Language Processing, Intelligent Workflow Automation

## Abstract
ActionIQ is an intelligent email productivity platform designed to transform unstructured email communication into actionable tasks and workflows. It uses Large Language Models and agentic AI techniques to analyze incoming emails, identify user responsibilities, extract deadline references, prioritize communications, and generate contextual response drafts. Its workflow architecture coordinates email analysis and task extraction, while a dashboard enables users to review tasks, monitor agent activity, and track completion. The proposed system can be extended through Gmail and Google Calendar APIs for authorized email retrieval and meeting assistance. Human review remains central: generated replies are drafts and external actions require explicit user approval. ActionIQ aims to reduce the time spent manually reading, sorting, and organizing emails while improving follow-through on commitments.

## Problem Statement
Email users receive messages containing requests, deadlines, meeting proposals, and commitments. Important actions can be overlooked because this information is embedded in unstructured text. Manually extracting and tracking each action is time-consuming. ActionIQ addresses this problem by applying generative AI and agentic workflows to convert email content into structured, prioritized actions.

## Objectives
1. Classify incoming email intent and generate concise summaries.
2. Extract action items and deadline references.
3. Assign explainable priority levels.
4. Generate contextual, editable reply drafts.
5. Track pending and completed tasks.
6. Maintain an activity log for transparency.
7. Provide a foundation for secure Gmail and Calendar integration.

## Technologies
- Languages: Python, JavaScript, HTML, CSS
- Frontend: React.js, Vite
- Backend: FastAPI, Pydantic
- Database: PostgreSQL supported; SQLite used for local demo
- GenAI model: Google Gemini
- Agent framework: LangGraph
- ORM: SQLAlchemy
- APIs: Gmail API, Google Calendar API, Google OAuth 2.0 (integration extension requiring credentials)
- Tools: VS Code, Git, GitHub, Google AI Studio

## Modules
1. Inbox Dashboard
2. Email Classification and Summarization
3. Task and Deadline Extraction
4. AI Priority Intelligence
5. Contextual Reply Drafting
6. Action Tracker
7. Agent Activity Log
8. External Integration Layer

## Architecture and Methodology
React frontend communicates with FastAPI REST endpoints. The backend retrieves email records from the database, invokes Gemini when configured (or a deterministic demo analyzer otherwise), coordinates the workflow through LangGraph when available, and persists results through SQLAlchemy. The workflow analyzes an email, classifies it, extracts action items, proposes deadlines and priorities, drafts a reply, stores tasks and logs, and presents results for user review.

## Expected Outcome
A working web application prototype demonstrating email analysis, action extraction, task prioritization, reply drafting, and task tracking through an AI-assisted workflow.

## Scope and Limitations
The delivered build includes a sample inbox and configurable Gemini integration. Real Gmail and Google Calendar connectivity requires OAuth credentials, enabled Google APIs, and a completed authorization flow. This prototype does not automatically send emails or create calendar events. Relative or ambiguous dates must be confirmed by the user.

## Security
Email content is treated as untrusted input. API keys remain on the backend. Generated replies are drafts, not sent messages. The user must approve external actions and verify extracted deadlines.
