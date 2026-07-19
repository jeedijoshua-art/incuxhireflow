import sys
import os
_BACKEND_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if _BACKEND_ROOT not in sys.path:
    sys.path.insert(0, _BACKEND_ROOT)

from database import SessionLocal
from models import Report
from typing import List, Dict, Optional
import json


def _to_dict(r: Report) -> Dict:
    weak_skills = []
    if r.weak_skills:
        try:
            weak_skills = json.loads(r.weak_skills)
        except Exception:
            weak_skills = []
    return {
        "id": str(r.id),
        "sessionId": r.session_id,
        "candidate": r.candidate,
        "role": r.role,
        "interviewType": r.interview_type,
        "score": r.score,
        "status": r.status,
        "filePath": r.file_path,
        "durationMinutes": r.duration_minutes,
        "weakSkills": weak_skills,
        "confidence": r.confidence,
        "attention": r.attention,
        "eyeContact": r.eye_contact,
        "emotion": r.emotion,
        "date": r.created_at.isoformat() if r.created_at else None,
    }


class DBReportService:
    @classmethod
    def get_all(cls) -> List[Dict]:
        db = SessionLocal()
        try:
            reports = db.query(Report).order_by(Report.id.desc()).all()
            return [_to_dict(r) for r in reports]
        finally:
            db.close()

    @classmethod
    def get_by_id(cls, r_id: str) -> Optional[Dict]:
        db = SessionLocal()
        try:
            r = db.query(Report).filter(Report.id == int(r_id)).first()
            return _to_dict(r) if r else None
        finally:
            db.close()

    @classmethod
    def create(cls, data: Dict) -> Dict:
        db = SessionLocal()
        try:
            weak_skills = data.get("weakSkills", [])
            r = Report(
                session_id=data.get("sessionId"),
                candidate=data.get("candidate", "Unknown"),
                role=data.get("role", "General"),
                interview_type=data.get("interviewType", "Unknown"),
                score=data.get("score", 0),
                status=data.get("status", "Completed"),
                file_path=data.get("filePath", ""),
                duration_minutes=data.get("durationMinutes", 0),
                weak_skills=json.dumps(weak_skills),
                confidence=data.get("confidence", 0),
                attention=data.get("attention", 0),
                eye_contact=data.get("eyeContact", 0),
                emotion=data.get("emotion", "Neutral"),
            )
            db.add(r)
            db.commit()
            db.refresh(r)
            return _to_dict(r)
        finally:
            db.close()