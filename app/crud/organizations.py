from haversine import haversine, Unit
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Select, text
from app.models import Activity, Organization, Building, organization_activity
from typing import List, Optional
from sqlalchemy.orm import selectinload
from app.schemas import RadiusRequest


async def get_organization_by_addr(
    city: str, street: str, house_number: int, session: AsyncSession
) -> List[Organization]:
    result = await session.execute(
        Select(Organization)
        .join(Building)
        .options(
            selectinload(Organization.phones),
            selectinload(Organization.activities)
            .selectinload(Activity.children)
            .selectinload(Activity.children),
        )
        .filter(
            Building.city.ilike(city),
            Building.street.ilike(street),
            Building.house_number == house_number,
        )
    )
    return list(result.scalars().unique().all())


async def get_organization_by_radius(
    data: RadiusRequest, session: AsyncSession
) -> list[Organization]:
    buildings = await session.execute(Select(Building))
    building_ids = []
    request_coord = (data.lat, data.lon)
    for building in buildings.scalars().unique():
        if (
            haversine(
                request_coord,
                (building.latitude, building.longitude),
                unit=Unit.KILOMETERS,
            )
            <= data.radius_km
        ):
            building_ids.append(building.id)
    organizations = await session.execute(
        Select(Organization)
        .filter(Organization.building_id.in_(building_ids))
        .options(
            selectinload(Organization.phones),
            selectinload(Organization.activities)
            .selectinload(Activity.children)
            .selectinload(Activity.children),
        )
    )
    return list(organizations.scalars().unique().all())


async def get_organization_by_name(name: str, session: AsyncSession) -> Organization:
    orgs = await session.execute(
        Select(Organization)
        .filter(Organization.name.ilike(name))
        .options(
            selectinload(Organization.phones),
            selectinload(Organization.activities)
            .selectinload(Activity.parent)
            .selectinload(Activity.parent),
        )
    )
    return orgs.scalars().unique().first()


async def get_organization_by_id(
    id: int, session: AsyncSession
) -> Optional[Organization]:
    org = await session.execute(
        Select(Organization)
        .filter(Organization.id == id)
        .options(
            selectinload(Organization.phones),
            selectinload(Organization.activities)
            .selectinload(Activity.children)
            .selectinload(Activity.children),
        )
    )
    return org.scalars().first()


async def get_organization_by_activity(
    activity_id: int, session: AsyncSession
) -> Optional[Organization]:
    subquery = Select(organization_activity.c.organization_id).where(
        organization_activity.c.activity_id == activity_id
    )
    orgs = await session.execute(
        Select(Organization)
        .filter(Organization.id.in_(subquery))
        .options(
            selectinload(Organization.phones),
            selectinload(Organization.activities)
            .selectinload(Activity.children)
            .selectinload(Activity.children),
        )
    )
    return orgs.scalars().unique().all()


async def search_organization_by_activity_name(
    activity_name: str, session: AsyncSession
) -> List[Organization]:
    stmt = text(
        """
            WITH RECURSIVE activity_child AS (
                SELECT id FROM activities WHERE LOWER(name) = LOWER(:name)
                UNION ALL
                SELECT a.id FROM activities a
                JOIN activity_child ad ON a.parent_id = ad.id
            )
            SELECT o.id FROM organizations o
            JOIN organization_activity oa ON oa.organization_id = o.id
            WHERE oa.activity_id IN (SELECT id FROM activity_child)
        """
    )
    print(stmt)
    res = await session.execute(stmt, {"name": activity_name})
    ords_ids = res.scalars().unique().all()

    result = await session.execute(
        Select(Organization)
        .filter(Organization.id.in_(ords_ids))
        .options(
            selectinload(Organization.phones),
            selectinload(Organization.activities)
            .selectinload(Activity.children)
            .selectinload(Activity.children),
        )
    )

    return list(result.scalars().unique().all())
