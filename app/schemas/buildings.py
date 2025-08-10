from pydantic import BaseModel, ConfigDict


class BuildingRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    city: str
    street: str
    house_number: int
    office_number: int


class RadiusRequest(BaseModel):
    lat: float
    lon: float
    radius_km: float
