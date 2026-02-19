from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.deps import get_current_user
from app.models import DemoRequest
from app.schemas import DemoRequestOut, DemoRequestStatusUpdate

router = APIRouter(prefix="/leads", tags=["leads"])


@router.get("", response_model=list[DemoRequestOut])
def list_leads(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return db.query(DemoRequest).order_by(DemoRequest.created_at.desc()).all()


@router.patch("/{lead_id}", response_model=DemoRequestOut)
def update_lead_status(lead_id: int, payload: DemoRequestStatusUpdate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    lead = db.query(DemoRequest).filter(DemoRequest.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    lead.status = payload.status
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead
