from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import Base, SessionLocal, engine
from app.core.security import hash_password
from app.models import ContentBlock, User
from app.routers import auth, content, leads, media, public

settings = get_settings()
app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(content.router, prefix=settings.api_prefix)
app.include_router(media.router, prefix=settings.api_prefix)
app.include_router(leads.router, prefix=settings.api_prefix)
app.include_router(public.router, prefix=settings.api_prefix)


def seed_data(db: Session):
    admin = db.query(User).filter(User.email == settings.admin_email).first()
    if not admin:
        admin = User(
            email=settings.admin_email,
            full_name=settings.admin_full_name,
            password_hash=hash_password(settings.admin_password),
            role="admin",
            is_active=True,
        )
        db.add(admin)

    defaults = [
        {
            "page_slug": "home",
            "key": "hero",
            "title": "АСУП ТГИД-07 SQL",
            "body": "Единый цифровой контур для расчета, паспортизации и управления эксплуатацией теплосетей.",
            "cta_text": "Запросить демо",
            "cta_link": "/demo",
            "sort_order": 1,
        },
        {
            "page_slug": "modeling",
            "key": "planning",
            "title": "Плановый и фактический режим",
            "body": "Моделирование текущего состояния сети с учетом дефектов, отключений и текущих нагрузок.",
            "cta_text": "Оставить заявку",
            "cta_link": "/demo",
            "sort_order": 1,
        },
        {
            "page_slug": "operations",
            "key": "maintenance",
            "title": "Управление ремонтами",
            "body": "ТОиР, опрессовка и журнал дефектов с привязкой к карте и статусами выполнения.",
            "cta_text": "Связаться",
            "cta_link": "/contacts",
            "sort_order": 1,
        },
    ]

    for item in defaults:
        exists = (
            db.query(ContentBlock)
            .filter(ContentBlock.page_slug == item["page_slug"], ContentBlock.key == item["key"])
            .first()
        )
        if not exists:
            db.add(ContentBlock(**item))

    db.commit()


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_data(db)
    finally:
        db.close()


@app.get("/health")
def health_check():
    return {"status": "ok"}
