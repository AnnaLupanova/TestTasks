from pydantic import BaseModel, ConfigDict
from typing import List
from app.schemas.buildings import BuildingRead


class ActivityRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str


class PhoneNumberRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    number: str


class OrganizationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    phones: List[PhoneNumberRead]
    building: BuildingRead
    activities: List[ActivityRead]
