from sqlalchemy import Column, Integer, String, DateTime, Float, Text, Date
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime, date

Base = declarative_base()

# User model for database
class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    name = Column(String)
    plan_type = Column(String, default="free")  # free, paid, premium
    credits = Column(Integer, default=5)
    stripe_account_id = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

# Report model
class Report(Base):
    __tablename__ = "reports"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True)  
    uuid = Column(String, unique=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    date_from = Column(Date)
    date_to = Column(Date)
    credit_used = Column(Integer, default=1)
    deleted_at = Column(DateTime(timezone=True), nullable=True)

# Earnings model for transaction tracking from Stripe
class Earning(Base):
    __tablename__ = "earnings"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True)
    amount = Column(Float)
    currency = Column(String, default="USD")
    date = Column(DateTime(timezone=True))
    platform = Column(String, default="stripe")
    transaction_id = Column(String, unique=True)
    source = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# Pydantic schemas for API validation
class UserCreate(BaseModel):
    email: str
    name: Optional[str] = None
    plan_type: Optional[str] = "free"
    credits: Optional[int] = 5

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: str
    email: str
    name: Optional[str]
    plan_type: str
    credits: int
    stripe_account_id: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]

class ReportCreate(BaseModel):
    date_from: date
    date_to: date

class ReportResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: str
    user_id: str
    uuid: str
    created_at: datetime
    date_from: date
    date_to: date
    credit_used: int

class EarningCreate(BaseModel):
    amount: float
    currency: str = "USD"
    date: Optional[datetime] = None
    platform: str = "stripe"
    transaction_id: str
    source: Optional[str] = None

class CreditBalanceResponse(BaseModel):
    credits: int
    plan_type: str