from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String(80), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    trips = relationship('Trip', backref='user', lazy=True)

class Trip(Base):
    __tablename__ = 'trips'
    id = Column(Integer, primary_key=True)
    destination = Column(String(200), nullable=False)
    start_date = Column(DateTime, default=datetime.utcnow)
    duration_days = Column(Integer, nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
