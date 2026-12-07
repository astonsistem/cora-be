import uuid
from datetime import date

from sqlalchemy import case, distinct, func, select, update
from sqlalchemy.orm import Session

from app.exceptions import BadRequestError, ForbiddenError
from app.models.customer_visits import CustomerVisits
from app.models.users import Users
from app.models.voucher import VoucherCodes, Vouchers
from app.schemas.customer_visit_schema import CustomerVisitCreate
from app.services.base_service import CrudService
from app.services.category_guard import CategoryGuard
from app.services.customer_service import CustomerService
from app.services.visit_filters import VisitFilters
from app.services.visit_period import VisitPeriod
from app.services.visit_scope import VisitScope

class CustomerVisitService(CrudService[CustomerVisits]):
    model = CustomerVisits
    label = "Customer visit"
    invalid_reference_message = "Invalid source or category reference"

    def __init__(self, db: Session, current_user: Users):
        super().__init__(db)
        self.user = current_user
        self.customers = CustomerService(db, current_user)
        self.scope = VisitScope(current_user)

    def get_or_404(self, obj_id) -> CustomerVisits:
        visit = super().get_or_404(obj_id)
        in_scope = self.db.scalar(
            self.scope.apply(select(CustomerVisits.visit_id).where(CustomerVisits.visit_id == visit.visit_id))
        )
        if in_scope is None:
            raise ForbiddenError("You can only access visits within your scope")
        return visit

    @staticmethod
    def _in_period(query, date_from: date | None, date_to: date | None):
        return VisitPeriod(date_from, date_to).apply(query)

    def _filtered(
        self,
        user_id: uuid.UUID | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        filters: VisitFilters | None = None,
    ):
        query = self.scope.apply(select(CustomerVisits))
        if user_id:
            query = query.where(CustomerVisits.user_id == user_id)
        if filters:
            query = filters.apply(query)
        return self._in_period(query, date_from, date_to)

    def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
        user_id: uuid.UUID | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        filters: VisitFilters | None = None,
    ) -> list[CustomerVisits]:
        query = self._filtered(user_id, date_from, date_to, filters).order_by(
            CustomerVisits.posted_at.desc(), CustomerVisits.visit_id
        )
        return list(self.db.scalars(query.offset(skip).limit(limit)))

    def count_all(
        self,
        user_id: uuid.UUID | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        filters: VisitFilters | None = None,
    ) -> int:
        subquery = self._filtered(user_id, date_from, date_to, filters).subquery()
        return self.db.scalar(select(func.count()).select_from(subquery)) or 0

    def get_summary(self, date_from: date | None = None, date_to: date | None = None) -> dict:
        query = self.scope.apply(
            select(
                func.count(CustomerVisits.visit_id),
                func.count(distinct(CustomerVisits.phone)),
            ).select_from(CustomerVisits)
        )
        total_visits, total_customers = self.db.execute(self._in_period(query, date_from, date_to)).one()
        return {"total_visits": total_visits, "total_customers": total_customers}

    def delete(self, visit: CustomerVisits) -> None:
        codes = list(self.db.scalars(select(VoucherCodes).where(VoucherCodes.visit_id == visit.visit_id)))
        for code in codes:
            for claim in code.claims:
                self.db.delete(claim)
        self.db.flush()
        for code in codes:
            self.db.delete(code)
        self.db.flush()
        self._release_quota(codes)
        super().delete(visit)

    def _release_quota(self, codes: list[VoucherCodes]) -> None:
        released: dict[uuid.UUID, int] = {}
        for code in codes:
            released[code.voucher_id] = released.get(code.voucher_id, 0) + 1
        for voucher_id, count in released.items():
            self.db.execute(
                update(Vouchers)
                .where(Vouchers.voucher_id == voucher_id)
                .values(
                    used_count=func.greatest(Vouchers.used_count - count, 0),
                    sold_out_at=case(
                        (func.greatest(Vouchers.used_count - count, 0) < Vouchers.quota_voucher, None),
                        else_=Vouchers.sold_out_at,
                    ),
                )
            )
        self.db.flush()

    def _build(self, data: CustomerVisitCreate) -> CustomerVisits:
        if data.customer_id:
            customer = self.customers.get_by_id(data.customer_id)
            if customer is None:
                raise BadRequestError("Customer tidak ditemukan di Master Customer")
            CategoryGuard(self.db).ensure_in_company(data.category_id, customer.branch.company_id)
        else:
            customer = self.customers.ensure_customer(
                data.customer_name, data.phone, data.category_id, data.branch_id
            )

        values = data.model_dump(exclude={"customer_id", "branch_id"})
        values.update(customer_id=customer.customer_id, customer_name=customer.name, phone=customer.phone or "")
        if customer.is_posted:
            values.update(
                is_posted_to_asis=True,
                posted_to_asis_at=customer.posted_at,
                asis_partner_id=customer.asis_partner_id,
            )
        return CustomerVisits(**values, user_id=self.user.user_id)
