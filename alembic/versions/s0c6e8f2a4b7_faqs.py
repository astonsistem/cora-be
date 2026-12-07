"""faqs

Revision ID: s0c6e8f2a4b7
Revises: r9b5d7e1a3c6
Create Date: 2026-12-07 10:00:00.000000

"""
import uuid
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = 's0c6e8f2a4b7'
down_revision: Union[str, Sequence[str], None] = 'r9b5d7e1a3c6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'faqs',
        sa.Column('faq_id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('question', sa.String(), nullable=False),
        sa.Column('answer', sa.Text(), nullable=False),
        sa.Column('sort_order', sa.Integer(), server_default='0', nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.func.now(), nullable=False),
    )
    op.create_index('ix_faqs_faq_id', 'faqs', ['faq_id'])

    faqs = sa.table(
        'faqs',
        sa.column('faq_id', postgresql.UUID(as_uuid=True)),
        sa.column('question', sa.String()),
        sa.column('answer', sa.Text()),
        sa.column('sort_order', sa.Integer()),
    )
    op.bulk_insert(faqs, [
        {'faq_id': uuid.uuid4(), 'sort_order': 1, 'question': 'Kenapa kode voucher customer bertanda minus?',
         'answer': 'Customer sudah mengisi form QR tetapi belum menekan klaim, jadi belum ada kode yang diterbitkan.'},
        {'faq_id': uuid.uuid4(), 'sort_order': 2, 'question': 'Kenapa customer dari QR tidak muncul di Master Customer?',
         'answer': 'Biasanya QR belum diberi cabang dan company punya lebih dari satu cabang. Isi cabang pada pengaturan QR. Customer juga akan dibuat otomatis saat voucher diklaim di sebuah outlet.'},
        {'faq_id': uuid.uuid4(), 'sort_order': 3, 'question': 'Posting ke ASIS gagal karena belum tersinkron, apa yang harus dilakukan?',
         'answer': 'Minta Admin menjalankan Sync ASIS di halaman Customer agar data cabang dan kategori tersinkron, lalu coba posting lagi.'},
        {'faq_id': uuid.uuid4(), 'sort_order': 4, 'question': 'Salah klaim voucher ke outlet, bisa dibatalkan?',
         'answer': 'Bisa, selama voucher belum ditandai digunakan (REDEEMED). Batalkan klaimnya di halaman Redeem Voucher, lalu klaim ulang ke outlet yang benar.'},
        {'faq_id': uuid.uuid4(), 'sort_order': 5, 'question': 'Bagaimana memposting banyak customer sekaligus?',
         'answer': 'Di halaman Customer, centang kotak pada baris customer yang Belum Posted atau pilih semua di halaman itu, lalu klik Post terpilih ke ASIS.'},
    ])


def downgrade() -> None:
    op.drop_index('ix_faqs_faq_id', table_name='faqs')
    op.drop_table('faqs')
