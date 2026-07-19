import sys
import os
_BACKEND_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if _BACKEND_ROOT not in sys.path:
    sys.path.insert(0, _BACKEND_ROOT)

from database import SessionLocal
from models import Question
from typing import List, Dict, Optional
from datetime import datetime
import json


def _to_dict(q: Question) -> Dict:
    return {
        "id": str(q.id),
        "question": q.question,
        "role": q.role,
        "category": q.category,
        "difficulty": q.difficulty,
        "expectedTime": q.expected_time,
        "isEnabled": q.is_enabled,
        "createdAt": q.created_at.isoformat() if q.created_at else None,
        "updatedAt": q.updated_at.isoformat() if q.updated_at else None,
        "expected_keywords": json.loads(q.expected_keywords) if q.expected_keywords else [],
        "expected_concepts": json.loads(q.expected_concepts) if q.expected_concepts else [],
        "ideal_answer": q.ideal_answer or "",
        "skills": json.loads(q.skills) if q.skills else [],
        "weight": q.weight,
    }


class DBQuestionService:
    @classmethod
    def get_all(cls) -> List[Dict]:
        db = SessionLocal()
        try:
            questions = db.query(Question).order_by(Question.id).all()
            return [_to_dict(q) for q in questions]
        finally:
            db.close()

    @classmethod
    def create(cls, data: Dict) -> Dict:
        db = SessionLocal()
        try:
            q = Question(
                question=data.get("question"),
                role=data.get("role"),
                category=data.get("category"),
                difficulty=data.get("difficulty"),
                expected_time=data.get("expectedTime", 120),
                is_enabled=data.get("isEnabled", True),
            )
            db.add(q)
            db.commit()
            db.refresh(q)
            return _to_dict(q)
        finally:
            db.close()

    @classmethod
    def update(cls, q_id: str, data: Dict) -> Optional[Dict]:
        db = SessionLocal()
        try:
            q = db.query(Question).filter(Question.id == int(q_id)).first()
            if not q:
                return None
            if "question" in data:
                q.question = data["question"]
            if "role" in data:
                q.role = data["role"]
            if "category" in data:
                q.category = data["category"]
            if "difficulty" in data:
                q.difficulty = data["difficulty"]
            if "expectedTime" in data:
                q.expected_time = data["expectedTime"]
            if "isEnabled" in data:
                q.is_enabled = data["isEnabled"]
            q.updated_at = datetime.utcnow()
            db.commit()
            db.refresh(q)
            return _to_dict(q)
        finally:
            db.close()

    @classmethod
    def delete(cls, q_id: str) -> bool:
        db = SessionLocal()
        try:
            q = db.query(Question).filter(Question.id == int(q_id)).first()
            if not q:
                return False
            db.delete(q)
            db.commit()
            return True
        finally:
            db.close()