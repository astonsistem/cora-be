from sqlalchemy import select

from app.models.faq import Faqs
from app.services.base_service import CrudService

class FaqService(CrudService[Faqs]):
    model = Faqs
    label = "FAQ"

    def get_all(self, skip: int = 0, limit: int = 100) -> list[Faqs]:
        query = select(Faqs).order_by(Faqs.sort_order, Faqs.created_at).offset(skip).limit(limit)
        return list(self.db.scalars(query))
