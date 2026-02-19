from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.deps import get_current_user
from app.models import MediaAsset
from app.schemas import MediaAssetCreate, MediaAssetOut

router = APIRouter(prefix="/media", tags=["media"])


@router.get("", response_model=list[MediaAssetOut])
def list_media(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return db.query(MediaAsset).order_by(MediaAsset.id.desc()).all()


@router.post("", response_model=MediaAssetOut)
def create_media(payload: MediaAssetCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    entity = MediaAsset(**payload.model_dump())
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity
