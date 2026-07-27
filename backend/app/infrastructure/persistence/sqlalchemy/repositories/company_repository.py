"""Company repository adapter."""

from sqlalchemy import or_, select

from app.domain.company.contracts.repository import CompanyRepository
from app.domain.company.entities.company import Company
from app.infrastructure.persistence.interface import SessionProvider
from app.infrastructure.persistence.sqlalchemy.models import CompanyORM


class SqlAlchemyCompanyRepository(CompanyRepository):
    def __init__(self, sessions: SessionProvider) -> None:
        self._sessions = sessions

    async def save_company(self, company: Company) -> Company:
        async with self._sessions.session() as session:
            orm = CompanyORM(
                name=company.name,
                industry=company.industry,
                products=company.products,
                technologies=company.technologies,
                security_contact=company.security_contact,
                security_page=company.security_page,
                disclosure_policy=company.disclosure_policy,
                report_preferences=company.report_preferences,
                known_stack=company.known_stack,
            )
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
            company.id = orm.id
            return company

    async def get_company(self, company_id: int) -> Company | None:
        async with self._sessions.session() as session:
            orm = await session.get(CompanyORM, company_id)
            return self._to_entity(orm) if orm else None

    async def search_companies(self, query: str, limit: int = 20) -> list[Company]:
        async with self._sessions.session() as session:
            pattern = f"%{query}%"
            result = await session.execute(
                select(CompanyORM)
                .where(or_(CompanyORM.name.ilike(pattern), CompanyORM.industry.ilike(pattern)))
                .limit(limit)
            )
            return [self._to_entity(orm) for orm in result.scalars().all()]

    @staticmethod
    def _to_entity(orm: CompanyORM) -> Company:
        return Company(
            id=orm.id,
            name=orm.name,
            industry=orm.industry,
            products=orm.products or [],
            technologies=orm.technologies or [],
            security_contact=orm.security_contact,
            security_page=orm.security_page,
            disclosure_policy=orm.disclosure_policy,
            report_preferences=orm.report_preferences or {},
            known_stack=orm.known_stack or [],
        )
