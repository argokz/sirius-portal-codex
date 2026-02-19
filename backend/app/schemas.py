from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginInput(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    full_name: str
    role: str
    is_active: bool


class ContentBlockBase(BaseModel):
    page_slug: str
    key: str
    title: str = ""
    body: str = ""
    cta_text: str | None = None
    cta_link: str | None = None
    sort_order: int = 0
    is_active: bool = True


class ContentBlockCreate(ContentBlockBase):
    pass


class ContentBlockUpdate(ContentBlockBase):
    pass


class ContentBlockOut(ContentBlockBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class MediaAssetBase(BaseModel):
    name: str
    url: str
    media_type: str = "image"
    alt_text: str | None = None


class MediaAssetCreate(MediaAssetBase):
    pass


class MediaAssetOut(MediaAssetBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class DemoRequestCreate(BaseModel):
    name: str
    company: str | None = None
    email: EmailStr
    phone: str | None = None
    message: str
    source: str = "site"


class DemoRequestStatusUpdate(BaseModel):
    status: str


class DemoRequestOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    company: str | None = None
    email: EmailStr
    phone: str | None = None
    message: str
    source: str
    status: str
    created_at: datetime
