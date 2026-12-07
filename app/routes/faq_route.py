import uuid

from fastapi import Depends, status

from app.core.response.envelope import ApiRouter
from app.dependencies import get_activity_logger, get_faq_service
from app.middleware.auth_middleware import get_current_user, superadmin_only
from app.schemas.faq_schema import FaqCreate, FaqResponse, FaqUpdate
from app.services.activity_logger import ActivityLogger, Module
from app.services.faq_service import FaqService

router = ApiRouter(prefix="/faqs", tags=["FAQ"], dependencies=[Depends(get_current_user)])

@router.get("/", response_model=list[FaqResponse])
def list_items(skip: int = 0, limit: int = 100, service: FaqService = Depends(get_faq_service)):
    return service.get_all(skip=skip, limit=min(max(limit, 1), 200))

@router.post("/", response_model=FaqResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(superadmin_only)])
def create_item(
    data: FaqCreate,
    service: FaqService = Depends(get_faq_service),
    activity: ActivityLogger = Depends(get_activity_logger),
):
    faq = service.create(data)
    activity.created(Module.master, "FAQ", faq.question)
    return faq

@router.patch("/{faq_id}", response_model=FaqResponse, dependencies=[Depends(superadmin_only)])
def update_item(
    faq_id: uuid.UUID,
    data: FaqUpdate,
    service: FaqService = Depends(get_faq_service),
    activity: ActivityLogger = Depends(get_activity_logger),
):
    faq = service.update(service.get_or_404(faq_id), data)
    activity.updated(Module.master, "FAQ", faq.question)
    return faq

@router.delete("/{faq_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(superadmin_only)])
def delete_item(
    faq_id: uuid.UUID,
    service: FaqService = Depends(get_faq_service),
    activity: ActivityLogger = Depends(get_activity_logger),
):
    faq = service.get_or_404(faq_id)
    question = faq.question
    service.delete(faq)
    activity.deleted(Module.master, "FAQ", question)
