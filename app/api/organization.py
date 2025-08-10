from fastapi import APIRouter, Depends, HTTPException, status
from app.crud.organizations import (
    get_organization_by_addr,
    get_organization_by_radius,
    get_organization_by_name,
    get_organization_by_id,
    get_organization_by_activity,
    search_organization_by_activity_name,
)
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import db
from typing import List
from fastapi import Depends, HTTPException, status, Security
from app.schemas import OrganizationRead, RadiusRequest
from app.settings import settings
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

router = APIRouter()


security = HTTPBearer()


def verify_api_key(credentials: HTTPAuthorizationCredentials = Security(security)):
    api_key = credentials.credentials
    print(api_key, api_key == settings.api_key)
    if api_key != settings.api_key:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Invalid API key"
        )
    return api_key


@router.get("/by-address", response_model=List[OrganizationRead])
async def get_orgs_by_addr(
    city: str,
    street: str,
    house_number: int,
    session: AsyncSession = Depends(db.get_session),
    api_key: str = Depends(verify_api_key),
):
    return await get_organization_by_addr(city, street, house_number, session)


@router.post("/by-radius", response_model=List[OrganizationRead])
async def get_orgs_by_radius(
    payload: RadiusRequest,
    session: AsyncSession = Depends(db.get_session),
    api_key: str = Depends(verify_api_key),
):
    return await get_organization_by_radius(payload, session)


@router.get("/by-name", response_model=OrganizationRead)
async def get_orgs_by_name(
    name: str,
    session: AsyncSession = Depends(db.get_session),
    api_key: str = Depends(verify_api_key),
):
    org = await get_organization_by_name(name, session)
    if not org:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found"
        )

    return org


@router.get("/search", response_model=List[OrganizationRead])
async def search_orgs(
    activity_name: str,
    session: AsyncSession = Depends(db.get_session),
    api_key: str = Depends(verify_api_key),
):
    org = await search_organization_by_activity_name(activity_name, session)
    return org


@router.get("/{organization_id}", response_model=OrganizationRead)
async def get_org(
    organization_id: int,
    session: AsyncSession = Depends(db.get_session),
    api_key: str = Depends(verify_api_key),
):
    org = await get_organization_by_id(organization_id, session)
    if not org:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found"
        )
    return org


@router.get("/by_activity/{activity_id}", response_model=List[OrganizationRead])
async def get_orgs_by_activity(
    activity_id: int,
    session: AsyncSession = Depends(db.get_session),
    api_key: str = Depends(verify_api_key),
):
    org = await get_organization_by_activity(activity_id, session)
    return org
