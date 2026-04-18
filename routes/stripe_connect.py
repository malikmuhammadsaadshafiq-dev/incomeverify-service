from fastapi import APIRouter, HTTPException, Depends, Header
from sqlalchemy.orm import Session
from models import User, Earning, EarningCreate
from database import get_db
import json
from datetime import datetime

# In production, use actual Stripe credentials
import stripe
import os

router = APIRouter()

# Mock environment - In production, replace with actual Stripe keys
STRIPE_CLIENT_ID = os.environ.get("STRIPE_CLIENT_ID", "mock_client_id")
stripe.api_key = os.environ.get("STRIPE_SECRET_KEY", "sk_test_mock")

@router.post("/stripe-connect")
async def create_stripe_connect_url(
    user_id: str,
    db: Session = Depends(get_db)
):
    """
    Returns OAuth URL for Stripe Connect integration
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Generate Stripe OAuth URL for Connect
    oauth_url = (
        f"https://connect.stripe.com/oauth/authorize?response_type=code&client_id={STRIPE_CLIENT_ID}&scope=read_only&state={user_id}"
    )
    
    return {"oauth_url": oauth_url}

@router.post("/stripe-connect/callback")
async def handle_stripe_callback(
    code: str,
    state: str,  # user_id passed as state parameter
    db: Session = Depends(get_db)
):
    """
    Handles Stripe Connect OAuth callback and saves account_id
    """
    try:
        # In production, verify the OAuth code with Stripe
        mock_stripe_account_id = f"acct_{state}_mock_account"
        
        user = db.query(User).filter(User.id == state).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        user.stripe_account_id = mock_stripe_account_id
        db.commit()
        
        return {"account_id": mock_stripe_account_id}
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/webhooks/stripe")
async def handle_stripe_webhook(
    webhook_data: dict,
    stripe_signature: str = Header(None),
    db: Session = Depends(get_db)
):
    """
    Listens to transaction updates from Stripe
    In production, verify the webhook signature with Stripe secret
    """
    try:
        event_type = webhook_data.get("type")
        
        if event_type == "payment_intent.succeeded":
            data = webhook_data.get("data", {}).get("object", {})
            
            # Extract relevant info and save as earnings
            new_earning = Earning(
                id=str(webhook_data.get("id", "mock")),
                user_id=data.get("metadata", {}).get("user_id", "mock_user"),
                amount=float(data.get("amount", 0)) / 100,  # Stripe amount in cents
                currency=data.get("currency", "usd").upper(),
                date=datetime.utcfromtimestamp(data.get("created", 0)),
                platform="stripe",
                transaction_id=data.get("id", "mock_txn"),
                source=json.dumps(data)
            )
            
            db.add(new_earning)
            db.commit()
            
        return {"received": True}
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))