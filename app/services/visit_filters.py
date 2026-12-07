import uuid
from dataclasses import dataclass
from typing import Literal

from sqlalchemy import String, cast, select

from app.models.category import Category
from app.models.customer_visits import CustomerVisits
from app.models.customers import Customers
from app.services.visit_expressions import VISIT_BRANCH

@dataclass
class VisitFilters:
    q: str | None = None
    source_id: uuid.UUID | None = None
    company_id: uuid.UUID | None = None
    category_id: uuid.UUID | None = None
    posted: bool | None = None
    branch_set: Literal["set", "unset"] | None = None

    def apply(self, query):
        if self.q and self.q.strip():
            query = query.where(self._search(self.q.strip()))
        if self.source_id:
            query = query.where(CustomerVisits.source_id == self.source_id)
        if self.company_id:
            company_categories = select(Category.category_id).where(Category.company_id == self.company_id)
            query = query.where(CustomerVisits.category_id.in_(company_categories))
        if self.category_id:
            query = query.where(CustomerVisits.category_id == self.category_id)
        if self.posted is not None:
            query = query.where(CustomerVisits.is_posted_to_asis.is_(True) if self.posted else CustomerVisits.is_posted_to_asis.isnot(True))
        if self.branch_set:
            query = query.outerjoin(Customers, CustomerVisits.customer_id == Customers.customer_id)
            query = query.where(VISIT_BRANCH.isnot(None) if self.branch_set == "set" else VISIT_BRANCH.is_(None))
        return query

    @staticmethod
    def _search(text: str):
        escaped = text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        pattern = f"%{escaped}%"
        return (
            CustomerVisits.customer_name.ilike(pattern, escape="\\")
            | CustomerVisits.phone.ilike(pattern, escape="\\")
            | cast(CustomerVisits.meta["voucher_codes"], String).ilike(pattern, escape="\\")
        )
