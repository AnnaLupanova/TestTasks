from app.db.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Float, Integer
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .organization import Organization


class Building(Base):
    __tablename__ = "buildings"

    city: Mapped[str] = mapped_column(String)
    street: Mapped[str] = mapped_column(String)
    house_number: Mapped[int] = mapped_column(Integer)
    office_number: Mapped[int] = mapped_column(Integer)
    latitude: Mapped[float] = mapped_column(Float)
    longitude: Mapped[float] = mapped_column(Float)

    organizations: Mapped[list["Organization"]] = relationship(
        back_populates="building", lazy="joined"
    )
