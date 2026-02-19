from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.deps import get_current_user
from app.models import ContentBlock
from app.schemas import ContentBlockCreate, ContentBlockOut, ContentBlockUpdate

router = APIRouter(prefix="/content", tags=["content"])


@router.get("", response_model=list[ContentBlockOut])
def list_content(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return db.query(ContentBlock).order_by(ContentBlock.page_slug.asc(), ContentBlock.sort_order.asc()).all()


@router.post("", response_model=ContentBlockOut)
def create_content(payload: ContentBlockCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    entity = ContentBlock(**payload.model_dump())
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity


@router.put("/{content_id}", response_model=ContentBlockOut)
def update_content(content_id: int, payload: ContentBlockUpdate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    entity = db.query(ContentBlock).filter(ContentBlock.id == content_id).first()
    if not entity:
        raise HTTPException(status_code=404, detail="Content not found")

    for key, value in payload.model_dump().items():
        setattr(entity, key, value)

    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity
