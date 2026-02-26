import asyncio
import random

from sqlalchemy import select, insert
from sqlalchemy.ext.asyncio import AsyncSession

from database.session import AsyncSessionLocal
from database.models.building import Building
from database.models.organization import Organization
from database.models.phone import OrganizationPhone
from database.models.activity import Activity
from database.models.links import organization_activities


async def get_or_create_building(session: AsyncSession, address: str, lat: float, lon: float) -> Building:
    obj = await session.scalar(select(Building).where(Building.address == address))
    if obj:
        return obj
    obj = Building(address=address, latitude=lat, longitude=lon)
    session.add(obj)
    await session.flush()
    return obj


async def get_or_create_activity(session: AsyncSession, name: str, parent: Activity | None = None) -> Activity:
    parent_id = parent.id if parent else None
    obj = await session.scalar(select(Activity).where(Activity.name == name, Activity.parent_id == parent_id))
    if obj:
        return obj
    obj = Activity(name=name, parent_id=parent_id)
    session.add(obj)
    await session.flush()
    return obj


async def create_org(session: AsyncSession, name: str, building: Building) -> Organization:
    obj = Organization(name=name, building_id=building.id)
    session.add(obj)
    await session.flush()
    return obj


async def add_phone(session: AsyncSession, org: Organization, phone: str) -> None:
    session.add(OrganizationPhone(organization_id=org.id, phone=phone))
    await session.flush()


async def link_activity(session: AsyncSession, org: Organization, act: Activity) -> None:
    await session.execute(
        insert(organization_activities).values(organization_id=org.id, activity_id=act.id)
    )
    await session.flush()


def rand_phone() -> str:
    # +7-9xx-xxx-xx-xx
    a = random.randint(900, 999)
    b = random.randint(100, 999)
    c = random.randint(10, 99)
    d = random.randint(10, 99)
    return f"+7-{a}-{b}-{c}-{d}"


def rand_suffix() -> str:
    return random.choice(["", "", "", "—", "•"])


def make_org_name() -> str:
    prefixes = ["ООО", "ИП", "АО"]
    a = ["Север", "Юг", "Восток", "Запад", "Альфа", "Омега", "Кварц", "Вектор", "Сфера", "Прайм", "Спектр"]
    b = ["Трейд", "Сервис", "Групп", "Лаб", "Тех", "Маркет", "Логистик", "Плюс", "Профи", "Строй", "Фуд"]
    c = ["", "", "", "24", "77", "PRO", "Center", "Line", "Hub"]

    p = random.choice(prefixes)
    name = f'{p} "{random.choice(a)} {random.choice(b)}{(" " + random.choice(c)).rstrip()}{rand_suffix()}"'
    return " ".join(name.replace("  ", " ").split())


async def seed() -> None:
    random.seed(42)

    async with AsyncSessionLocal() as session:
        any_org = await session.scalar(select(Organization.id).limit(1))
        if any_org:
            print("Seed: organizations already exist, skip.")
            return

        buildings = []
        addresses = [
            ("Москва, ул. Ленина 1", 55.751, 37.618),
            ("Москва, ул. Тверская 10", 55.757, 37.615),
            ("Москва, ул. Блюхера 32/1", 55.780, 37.700),
            ("Москва, пр-т Мира 15", 55.770, 37.633),
            ("Москва, ул. Пушкина 7", 55.760, 37.605),
            ("Москва, ул. Садовая 22", 55.735, 37.625),
            ("Москва, ул. Бауманская 9", 55.773, 37.679),
            ("Москва, ул. Кутузова 5", 55.743, 37.545),
            ("Москва, ул. Нагатинская 3", 55.683, 37.662),
            ("Москва, ул. Академика 12", 55.800, 37.530),
        ]
        for addr, lat, lon in addresses:
            buildings.append(await get_or_create_building(session, addr, lat, lon))

        # Верхний уровень
        food = await get_or_create_activity(session, "Еда")
        cars = await get_or_create_activity(session, "Автомобили")
        services = await get_or_create_activity(session, "Услуги")
        build = await get_or_create_activity(session, "Строительство")
        it = await get_or_create_activity(session, "IT")

        # Уровень 2
        meat = await get_or_create_activity(session, "Мясная продукция", parent=food)
        dairy = await get_or_create_activity(session, "Молочная продукция", parent=food)
        bakery = await get_or_create_activity(session, "Выпечка", parent=food)

        trucks = await get_or_create_activity(session, "Грузовые", parent=cars)
        light = await get_or_create_activity(session, "Легковые", parent=cars)

        repair = await get_or_create_activity(session, "Ремонт", parent=services)
        delivery = await get_or_create_activity(session, "Доставка", parent=services)
        cleaning = await get_or_create_activity(session, "Клининг", parent=services)

        materials = await get_or_create_activity(session, "Материалы", parent=build)
        works = await get_or_create_activity(session, "Работы", parent=build)

        dev = await get_or_create_activity(session, "Разработка", parent=it)
        infra = await get_or_create_activity(session, "Инфраструктура", parent=it)

        # Уровень 3
        parts = await get_or_create_activity(session, "Запчасти", parent=light)
        accs = await get_or_create_activity(session, "Аксессуары", parent=light)

        webdev = await get_or_create_activity(session, "Web", parent=dev)
        mobile = await get_or_create_activity(session, "Mobile", parent=dev)


        activity_pool = [
            food, meat, dairy, bakery,
            cars, trucks, light, parts, accs,
            services, repair, delivery, cleaning,
            build, materials, works,
            it, dev, infra, webdev, mobile,
        ]

        created = 0
        used_names = set()

        while created < 40:
            name = make_org_name()
            if name in used_names:
                continue
            used_names.add(name)

            b = random.choice(buildings)
            org = await create_org(session, name, b)

            await add_phone(session, org, rand_phone())
            if random.random() < 0.35:
                await add_phone(session, org, rand_phone())

            acts = random.sample(activity_pool, k=2)
            for a in acts:
                await link_activity(session, org, a)

            created += 1

        await session.commit()
        print("Seed: created 40 organizations, buildings + activities")


if __name__ == "__main__":
    asyncio.run(seed())
