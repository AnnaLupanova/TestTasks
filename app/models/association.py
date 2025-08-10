from app.db.database import Base
from sqlalchemy import ForeignKey, Table, Column

organization_activity = Table(
    "organization_activity",
    Base.metadata,
    Column(
        "organization_id",
        ForeignKey("organizations.id"),
        nullable=False,
        primary_key=True,
    ),
    Column(
        "activity_id", ForeignKey("activities.id"), nullable=False, primary_key=True
    ),
)
