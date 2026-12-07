"""more faqs

Revision ID: t1d7f9a3b5c8
Revises: s0c6e8f2a4b7
Create Date: 2026-12-07 11:00:00.000000

"""
import uuid
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = 't1d7f9a3b5c8'
down_revision: Union[str, Sequence[str], None] = 's0c6e8f2a4b7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

NEW_FAQS = [
    (0, 'Fitur apa saja yang ada di CORA?',
     'Dashboard untuk ringkasan data, Customer Visit untuk mencatat kunjungan (manual atau lewat QR), Customer sebagai master data yang diposting ke ASIS, '
     'Voucher dan QR Code untuk promosi, Redeem Voucher untuk klaim di outlet, Laporan, serta Master Data, Activity Log, dan Deleted untuk Admin.'),
    (6, 'Apa bedanya Customer Visit dan Customer?',
     'Customer Visit adalah catatan setiap kunjungan, termasuk dari QR. Customer adalah data master yang diposting ke ASIS. '
     'Satu customer bisa punya banyak visit.'),
    (7, 'Apa saja yang bisa dilakukan tiap peran?',
     'Sales mencatat visit dan customer. Branch Manager mengelola data cabangnya, melakukan redeem, dan melihat laporan. '
     'Operational Manager juga mengelola Master Data, Voucher, dan Activity Log.'),
    (8, 'Bagaimana customer mengklaim voucher?',
     'Customer scan QR, mengisi data dirinya, lalu menekan tombol klaim yang berlaku sekitar 24 jam. Kode voucher terbit saat klaim ditekan. '
     'Setelah itu petugas memasukkan kode itu di Redeem Voucher.'),
    (9, 'Kapan kuota voucher berkurang?',
     'Saat customer menekan klaim dan kode terbit, bukan saat voucher dipakai. Customer yang hanya mengisi QR tanpa klaim tidak memakai kuota.'),
    (10, 'Kenapa voucher tidak bisa diklaim?',
     'Penyebab umumnya voucher sudah kedaluwarsa, kuotanya habis, outlet yang dipilih tidak termasuk cabang yang diizinkan, atau kodenya salah ketik.'),
    (11, 'Bagaimana cara menandai voucher sudah digunakan?',
     'Buka daftar Klaim Voucher di halaman Customer Visit, lalu tandai klaimnya sebagai digunakan (REDEEMED). Setelah itu klaim terkunci dan tidak bisa dibatalkan.'),
    (12, 'Customer yang terhapus bisa dikembalikan?',
     'Bisa. Admin membukanya lewat menu profil, pilih Deleted, lalu memulihkan datanya.'),
    (13, 'Kenapa visit tidak punya cabang?',
     'QR yang dipakai belum diberi cabang, dan sales atau customernya juga tidak terhubung ke cabang. Atur cabang pada QR agar visit berikutnya terisi.'),
    (14, 'Bagaimana mengulang tutorial?',
     'Buka menu profil di pojok kanan atas, lalu pilih Panduan. Tutorial bisa diulang kapan saja.'),
]


def upgrade() -> None:
    faqs = sa.table(
        'faqs',
        sa.column('faq_id', postgresql.UUID(as_uuid=True)),
        sa.column('question', sa.String()),
        sa.column('answer', sa.Text()),
        sa.column('sort_order', sa.Integer()),
    )
    op.bulk_insert(faqs, [
        {'faq_id': uuid.uuid4(), 'sort_order': order, 'question': question, 'answer': answer}
        for order, question, answer in NEW_FAQS
    ])


def downgrade() -> None:
    faqs = sa.table('faqs', sa.column('question', sa.String()))
    op.execute(faqs.delete().where(faqs.c.question.in_([question for _, question, _ in NEW_FAQS])))
