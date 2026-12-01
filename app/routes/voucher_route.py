import uuid

from fastapi import Depends, Response, status

from app.core.response.envelope import ApiRouter
from app.dependencies import get_activity_logger, get_voucher_service
from app.middleware.auth_middleware import admin_only, manager_only
from app.models.voucher import VoucherStatus
from app.schemas.voucher_schema import (
    VoucherCreate,
    VoucherDesignUpdate,
    VoucherDetail,
    VoucherResponse,
    VoucherUpdate,
)
from app.services.activity_logger import Action, ActivityLogger, Module
from app.services.voucher_service import VoucherService

router = ApiRouter(prefix="/vouchers", tags=["Voucher"])

@router.get("/", response_model=None, dependencies=[Depends(manager_only)])
def list_vouchers(
    voucher_status: VoucherStatus | None = None,
    company_id: uuid.UUID | None = None,
    include_design: bool = False,
    skip: int = 0,
    limit: int = 100,
    response: Response = None,
    service: VoucherService = Depends(get_voucher_service),
):
    status_value = voucher_status.value if voucher_status else None
    response.headers["X-Total-Count"] = str(service.count_all(status_value, company_id))
    vouchers = service.get_all(
        skip=skip, limit=limit, status=status_value, company_id=company_id, include_design=include_design
    )
    schema = VoucherDetail if include_design else VoucherResponse
    return [schema.model_validate(voucher) for voucher in vouchers]

@router.get("/archived", response_model=list[VoucherResponse], dependencies=[Depends(manager_only)])
def list_archived_vouchers(
    search: str | None = None,
    skip: int = 0,
    limit: int = 100,
    response: Response = None,
    service: VoucherService = Depends(get_voucher_service),
):
    response.headers["X-Total-Count"] = str(service.count_archived(search))
    return service.get_archived(skip=skip, limit=limit, search=search)

@router.post(
    "/",
    response_model=VoucherDetail,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(admin_only)],
)
def create_voucher(
    data: VoucherCreate,
    service: VoucherService = Depends(get_voucher_service),
    activity: ActivityLogger = Depends(get_activity_logger),
):
    voucher = service.create(data)
    activity.record(Action.create, Module.voucher, f'Membuat voucher "{voucher.voucher_name}"')
    return voucher

@router.get("/{voucher_id}", response_model=VoucherDetail, dependencies=[Depends(manager_only)])
def get_voucher(voucher_id: uuid.UUID, service: VoucherService = Depends(get_voucher_service)):
    return service.get_or_404(voucher_id)

@router.patch("/{voucher_id}", response_model=VoucherDetail, dependencies=[Depends(admin_only)])
def update_voucher(
    voucher_id: uuid.UUID,
    data: VoucherUpdate,
    service: VoucherService = Depends(get_voucher_service),
    activity: ActivityLogger = Depends(get_activity_logger),
):
    voucher = service.update(service.get_or_404(voucher_id), data)
    activity.record(Action.update, Module.voucher, f'Mengubah voucher "{voucher.voucher_name}"')
    return voucher

@router.patch("/{voucher_id}/design", response_model=VoucherDetail, dependencies=[Depends(admin_only)])
def update_voucher_design(
    voucher_id: uuid.UUID,
    data: VoucherDesignUpdate,
    service: VoucherService = Depends(get_voucher_service),
    activity: ActivityLogger = Depends(get_activity_logger),
):
    voucher = service.update_design(service.get_or_404(voucher_id), data.design)
    activity.record(Action.update, Module.voucher, f'Mengubah desain voucher "{voucher.voucher_name}"')
    return voucher

@router.post("/{voucher_id}/archive", response_model=VoucherDetail, dependencies=[Depends(admin_only)])
def archive_voucher(
    voucher_id: uuid.UUID,
    service: VoucherService = Depends(get_voucher_service),
    activity: ActivityLogger = Depends(get_activity_logger),
):
    voucher = service.archive(service.get_or_404(voucher_id))
    activity.record(Action.update, Module.voucher, f'Mengarsipkan voucher "{voucher.voucher_name}"')
    return voucher

@router.post("/{voucher_id}/unarchive", response_model=VoucherDetail, dependencies=[Depends(admin_only)])
def unarchive_voucher(
    voucher_id: uuid.UUID,
    service: VoucherService = Depends(get_voucher_service),
    activity: ActivityLogger = Depends(get_activity_logger),
):
    voucher = service.unarchive(service.get_archived_or_404(voucher_id))
    activity.record(Action.update, Module.voucher, f'Mengaktifkan kembali voucher "{voucher.voucher_name}"')
    return voucher

@router.delete("/{voucher_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(admin_only)])
def delete_voucher(
    voucher_id: uuid.UUID,
    service: VoucherService = Depends(get_voucher_service),
    activity: ActivityLogger = Depends(get_activity_logger),
):
    voucher = service.get_or_404(voucher_id)
    name = voucher.voucher_name
    service.delete(voucher)
    activity.record(Action.delete, Module.voucher, f'Menghapus voucher "{name}"')
