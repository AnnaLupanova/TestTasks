from app.db.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from typing import TYPE_CHECKING
from app.models.association import organization_activity

if TYPE_CHECKING:
    from .activities import Activity
    from .building import Building


class Organization(Base):
    __tablename__ = "organizations"

    name: Mapped[str] = mapped_column(String(100), unique=True)
    building_id: Mapped[int] = mapped_column(ForeignKey("buildings.id"))

    building: Mapped["Building"] = relationship(
        "Building", back_populates="organizations", lazy="joined"
    )
    activities: Mapped[list["Activity"]] = relationship(
        "Activity",
        secondary=organization_activity,
        back_populates="organizations",
        lazy="selectin",
    )

    phones: Mapped[list["PhoneNumber"]] = relationship(
        back_populates="organization", lazy="selectin"
    )


class PhoneNumber(Base):
    __tablename__ = "phone_numbers"

    number: Mapped[str] = mapped_column(String(16), unique=True)
    organization_id: Mapped[int] = mapped_column(ForeignKey("organizations.id"))
    organization: Mapped["Organization"] = relationship(
        "Organization", back_populates="phones", lazy="joined"
    )
