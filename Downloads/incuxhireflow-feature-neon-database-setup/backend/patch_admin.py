with open("api/routes/admin.py", "r", encoding="utf-8") as f:
    content = f.read()

old_import = '''from in_memory_services import (
    UserService,
    SessionService,
    QuestionService,
    TemplateService,
    ReportService,
    AnalyticsService,
    PlatformConfigurationService
)'''

new_import = '''from in_memory_services import (
    UserService,
    SessionService,
    QuestionService,
    TemplateService,
    ReportService,
    AnalyticsService,
    PlatformConfigurationService
)
from database import SessionLocal
from models import User, Interview, Answer
from sqlalchemy import func'''

old_func = '''@router.get("/dashboard")
def get_dashboard():
    stats = AnalyticsService.get_overview({})
    
    all_users = UserService.get_all()
    recent_users = sorted(all_users, key=lambda x: x.get("joinDate", ""), reverse=True)[:5]
    
    all_reports = ReportService.get_all()
    recent_reports = sorted(all_reports, key=lambda x: x.get("date", ""), reverse=True)[:5]
    
    return {
        "activeUsers": stats.get("activeUsers", 0), # note: get_overview doesn't return activeUsers anymore, but let's add it back or mock
        "completedInterviews": stats.get("completionRate", 0), # mock for now since it's just the dash
        "averageScore": stats.get("averageScore", 0),
        "activeInterviews": 0,
        "recentUsers": recent_users,
        "recentReports": recent_reports
    }'''

new_func = '''@router.get("/dashboard")
def get_dashboard():
    db = SessionLocal()
    try:
        active_users = db.query(User).count()
        completed_interviews = db.query(Interview).filter(Interview.status == "completed").count()
        active_interviews = db.query(Interview).filter(Interview.status == "in_progress").count()

        avg_score = db.query(func.avg(Answer.score)).scalar()
        average_score = round(avg_score, 1) if avg_score else 0

        recent_users_q = db.query(User).order_by(User.created_at.desc()).limit(5).all()
        recent_users = [{"name": u.name, "email": u.email} for u in recent_users_q]

        recent_interviews_q = db.query(Interview).order_by(Interview.start_time.desc()).limit(5).all()
        recent_reports = []
        for interview in recent_interviews_q:
            avg_interview_score = db.query(func.avg(Answer.score)).filter(Answer.interview_id == interview.id).scalar()
            recent_reports.append({
                "role": interview.job_role or "General",
                "score": round(avg_interview_score, 1) if avg_interview_score else 0
            })

        return {
            "activeUsers": active_users,
            "completedInterviews": completed_interviews,
            "averageScore": average_score,
            "activeInterviews": active_interviews,
            "recentUsers": recent_users,
            "recentReports": recent_reports
        }
    finally:
        db.close()'''

content = content.replace(old_import, new_import)
content = content.replace(old_func, new_func)

with open("api/routes/admin.py", "w", encoding="utf-8") as f:
    f.write(content)

print("Patched admin.py successfully!")
