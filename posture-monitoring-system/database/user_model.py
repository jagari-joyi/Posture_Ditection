from sqlalchemy import Column, String, DateTime, Float
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<User(username={self.username}, email={self.email})>"

class UserSession(Base):
    __tablename__ = "user_sessions"

    id = Column(String, primary_key=True)
    user_id = Column(String)
    posture_score = Column(Float)
    duration = Column(Float)  # in minutes
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<UserSession(user_id={self.user_id}, score={self.posture_score})>"
