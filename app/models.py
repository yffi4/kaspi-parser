from sqlalchemy import String, DateTime, TIMESTAMP, Float, UUID, Text, JSON, Numeric, Integer
from sqlalchemy.orm import Mapped, mapped_column
from database import Base
from datetime import datetime

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(UUID, primary_key=True, index=True)
    url: Mapped[str] = mapped_column(Text, unique=True, index=True)
    title: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(Text)
    min_price: Mapped[float] = mapped_column(Numeric)
    max_price: Mapped[float] = mapped_column(Numeric)
    rating: Mapped[float] = mapped_column(Float)
    reviews_count: Mapped[int] = mapped_column(Integer)
    images: Mapped[list[str]] = mapped_column(JSON)
    sellers_count: Mapped[int] = mapped_column(Integer)
    characteristics: Mapped[dict] = mapped_column(JSON)
    last_scraped_at: Mapped[datetime] = mapped_column(TIMESTAMP, default=datetime.utcnow)
    extra: Mapped[dict] = mapped_column(JSON)