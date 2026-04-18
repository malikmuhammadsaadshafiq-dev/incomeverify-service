from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import and_
from models import Report, ReportCreate, ReportResponse
from database import get_db
import uuid
from datetime import datetime, timedelta

router = APIRouter()

@router.post("/", response_model=ReportResponse)
async def create_report(
    report_data: ReportCreate,
    user_id: str,
    db: Session = Depends(get_db)
):
    """
    Creates a new report, validates credit, and stores report metadata
    """
    from routes.user import get_user_balance, update_user_credits
    
    # Get user balance
    user_balance = await get_user_balance(user_id, db)
    
    if user_balance.credits <= 0:
        raise HTTPException(
            status_code=402, 
            detail="Insufficient credits. Please upgrade your plan."
        )
    
    # Check date range validity
    if report_data.date_from >= report_data.date_to:
        raise HTTPException(
            status_code=400, 
            detail="Invalid date range. 'from' date must be before 'to' date."
        )
    
    # Generate unique UUID for report
    report_uuid = str(uuid.uuid4())
    
    # Create report record
    new_report = Report(
        id=str(uuid.uuid4()),
        user_id=user_id,
        uuid=report_uuid,
        date_from=report_data.date_from,
        date_to=report_data.date_to,
        credit_used=1  # Each report uses 1 credit
    )
    
    # Deduct credit
    await update_user_credits(user_id, -1, db)
    
    db.add(new_report)
    db.commit()
    db.refresh(new_report)
    
    return new_report

@router.get("/{report_uuid}")
async def get_report_by_uuid(
    report_uuid: str,
    db: Session = Depends(get_db)
):
    """
    Returns sanitized JSON report data
    """
    report = db.query(Report).filter(
        and_(
            Report.uuid == report_uuid,
            Report.deleted_at.is_(None)
        )
    ).first()
    
    if not report:
        raise HTTPException(status_code=404, detail="Report not found or expired")
    
    # Generate mock sanitized income data based on date range
    # In production, this would pull from actual sources
    days_between = (report.date_to - report.date_from).days + 1
    
    return {
        "report_id": report.uuid,
        "period": {
            "from": report.date_from.isoformat(),
            "to": report.date_to.isoformat()
        },
        "income_summary": {
            "total_income": days_between * 150,  # Mock $150/day
            "income_sources": ["Stripe Connect", "Contract Work"],
            "business_type": "Software Development"
        },
        "generated_at": report.created_at.isoformat()
    }