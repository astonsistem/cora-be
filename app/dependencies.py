from functools import lru_cache

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.core.database.database import get_db
from app.middleware.auth_middleware import get_current_user
from app.models.users import Users
from app.services.activity_log_service import ActivityLogService
from app.services.activity_logger import ActivityLogger
from app.services.asis_credential_service import AsisCredentialService
from app.services.asis_sync_service import AsisSyncService
from app.services.company_scope import CompanyScope
from app.services.auth_service import AuthService
from app.services.branch_service import BranchService
from app.services.category_service import CategoryService
from app.services.company_service import CompanyService
from app.services.customer_post_service import CustomerPostService
from app.services.data_reset_service import DataResetService
from app.services.customer_service import CustomerService
from app.services.customer_sync_service import CustomerSyncService, SyncState
from app.services.customer_visit_service import CustomerVisitService
from app.services.report_service import ReportService
from app.services.faq_service import FaqService
from app.services.source_service import SourceService
from app.services.user_service import UserService
from app.services.visit_stats_service import VisitStatsService
from app.services.qr_visit_service import QrVisitService
from app.services.visit_question_service import VisitQuestionService
from app.services.voucher_claim_service import VoucherClaimService
from app.services.voucher_issue_service import VoucherIssueService
from app.services.voucher_qr_service import VoucherQrService
from app.services.voucher_redeem_service import VoucherRedeemService
from app.services.voucher_service import VoucherService

def get_activity_log_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> ActivityLogService:
    return ActivityLogService(db, current_user)

def get_activity_logger(
    request: Request,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> ActivityLogger:
    return ActivityLogger(db, current_user, request)

def get_branch_service(db: Session = Depends(get_db)) -> BranchService:
    return BranchService(db)

def get_category_service(db: Session = Depends(get_db)) -> CategoryService:
    return CategoryService(db)

def get_company_service(db: Session = Depends(get_db)) -> CompanyService:
    return CompanyService(db)

def get_source_service(db: Session = Depends(get_db)) -> SourceService:
    return SourceService(db)

def get_faq_service(db: Session = Depends(get_db)) -> FaqService:
    return FaqService(db)

def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)

def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    return AuthService(UserService(db))

def get_customer_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> CustomerService:
    return CustomerService(db, current_user)

def get_data_reset_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> DataResetService:
    return DataResetService(db, current_user)

def get_customer_visit_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> CustomerVisitService:
    return CustomerVisitService(db, current_user)

def get_report_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> ReportService:
    return ReportService(db, current_user)

def get_voucher_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> VoucherService:
    return VoucherService(db, current_user)

def get_voucher_qr_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> VoucherQrService:
    return VoucherQrService(db, current_user)

def get_visit_question_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> VisitQuestionService:
    return VisitQuestionService(db, current_user)

def get_voucher_claim_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> VoucherClaimService:
    return VoucherClaimService(db, current_user)

def get_qr_visit_service(db: Session = Depends(get_db)) -> QrVisitService:
    return QrVisitService(db)

def get_voucher_issue_service(db: Session = Depends(get_db)) -> VoucherIssueService:
    return VoucherIssueService(db)

def get_voucher_redeem_service(db: Session = Depends(get_db)) -> VoucherRedeemService:
    return VoucherRedeemService(db)

def get_visit_stats_service(db: Session = Depends(get_db)) -> VisitStatsService:
    return VisitStatsService(db)

def get_customer_post_service(db: Session = Depends(get_db)) -> CustomerPostService:
    return CustomerPostService(db)

def get_asis_sync_service(
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user),
) -> AsisSyncService:
    return AsisSyncService(db, scope=CompanyScope(current_user))

def get_asis_credential_service(db: Session = Depends(get_db)) -> AsisCredentialService:
    return AsisCredentialService(db)

@lru_cache
def get_customer_sync_service() -> CustomerSyncService:
    return CustomerSyncService(SyncState())
