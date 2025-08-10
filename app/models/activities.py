from app.db.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from app.models.association import organization_activity
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .organization import Organization


class Activity(Base):
    __tablename__ = "activities"

    name: Mapped[str] = mapped_column(String)
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("activities.id"))
    parent: Mapped["Activity"] = relationship(
        back_populates="children", remote_side=lambda: Activity.id, lazy="selectin"
    )
    organizations: Mapped[list["Organization"]] = relationship(
        secondary=organization_activity, back_populates="activities", lazy="selectin"
    )
    children: Mapped[list["Activity"]] = relationship(
        back_populates="parent", cascade="all, delete-orphan", lazy="selectin"
    )
