from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    google_id = Column(String, unique=True, nullable=True)
    profile_image = Column(String, nullable=True)
    role = Column(String, default="candidate")
    created_at = Column(DateTime, default=datetime.utcnow)

    interviews = relationship("Interview", back_populates="candidate")
    resume_reports = relationship("ResumeReport", back_populates="candidate")

class ResumeReport(Base):
    __tablename__ = "resume_reports"
    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("users.id"))
    resume_url = Column(String, nullable=True)
    resume_score = Column(Float, nullable=True)
    strengths = Column(Text, nullable=True)
    weaknesses = Column(Text, nullable=True)
    skills = Column(Text, nullable=True)
    ats_score = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    candidate = relationship("User", back_populates="resume_reports")

class Interview(Base):
    __tablename__ = "interviews"
    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("users.id"))
    job_role = Column(String, nullable=True)
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime, nullable=True)
    status = Column(String, default="in_progress")

    candidate = relationship("User", back_populates="interviews")
    behavior_reports = relationship("BehaviorReport", back_populates="interview")
    answers = relationship("Answer", back_populates="interview")

class BehaviorReport(Base):
    __tablename__ = "behavior_reports"
    id = Column(Integer, primary_key=True, index=True)
    interview_id = Column(Integer, ForeignKey("interviews.id"))
    confidence = Column(Float, nullable=True)
    eye_contact = Column(Float, nullable=True)
    emotion = Column(String, nullable=True)
    head_pose = Column(String, nullable=True)
    violations = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    interview = relationship("Interview", back_populates="behavior_reports")

class Answer(Base):
    __tablename__ = "answers"
    id = Column(Integer, primary_key=True, index=True)
    interview_id = Column(Integer, ForeignKey("interviews.id"))
    question = Column(Text, nullable=True)
    answer = Column(Text, nullable=True)
    score = Column(Float, nullable=True)
    feedback = Column(Text, nullable=True)

    interview = relationship("Interview", back_populates="answers")

class Question(Base):
    __tablename__ = "questions"
    id = Column(Integer, primary_key=True, index=True)
    role = Column(String, nullable=True)
    difficulty = Column(String, nullable=True)
    question = Column(Text, nullable=False)
    category = Column(String, nullable=True)
    expected_time = Column(Integer, default=120)
    is_enabled = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    expected_keywords = Column(Text, nullable=True)
    expected_concepts = Column(Text, nullable=True)
    ideal_answer = Column(Text, nullable=True)
    skills = Column(Text, nullable=True)
    weight = Column(Float, default=1.0)
class Report(Base):
    __tablename__ = "interview_reports"
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, nullable=True)
    candidate = Column(String, default="Unknown")
    role = Column(String, default="General")
    interview_type = Column(String, default="Unknown")
    score = Column(Integer, default=0)
    status = Column(String, default="Completed")
    file_path = Column(String, nullable=True)
    duration_minutes = Column(Integer, default=0)
    weak_skills = Column(Text, nullable=True)
    confidence = Column(Float, default=0)
    attention = Column(Float, default=0)
    eye_contact = Column(Float, default=0)
    emotion = Column(String, default="Neutral")
    created_at = Column(DateTime, default=datetime.utcnow)