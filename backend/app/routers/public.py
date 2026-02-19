from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import ContentBlock, DemoRequest
from app.schemas import ContentBlockOut, DemoRequestCreate, DemoRequestOut

router = APIRouter(prefix="/public", tags=["public"])


@router.get("/pages/{slug}", response_model=list[ContentBlockOut])
def page_content(slug: str, db: Session = Depends(get_db)):
    return (
        db.query(ContentBlock)
        .filter(ContentBlock.page_slug == slug, ContentBlock.is_active.is_(True))
        .order_by(ContentBlock.sort_order.asc())
        .all()
    )


@router.post("/demo-requests", response_model=DemoRequestOut)
def create_demo_request(payload: DemoRequestCreate, db: Session = Depends(get_db)):
    lead = DemoRequest(**payload.model_dump())
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead


@router.post("/contact", response_model=DemoRequestOut)
def contact_message(payload: DemoRequestCreate, db: Session = Depends(get_db)):
    if not payload.message:
        raise HTTPException(status_code=400, detail="Message is required")
    lead = DemoRequest(**payload.model_dump())
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead
