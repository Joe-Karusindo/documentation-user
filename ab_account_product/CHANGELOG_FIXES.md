# Revisi konservatif ab_account_product (Odoo 16)

## Evaluasi ulang

Revisi pertama terlalu agresif dan **tidak boleh dipakai sebagai pengganti penuh** modul lama:
- Dependensi diganti / dipangkas
- View & security baru ditambahkan (bisa menghapus view lama saat upgrade)
- Mixin AccessError server-side
- `lot_id.expiry_date` diganti ke `expiration_date` + depend `product_expiry`

Itu berisiko merusak instalasi yang sudah stabil.

## Revisi ini (aman)

Hanya perbaikan bug di file Python, perilaku sedekat mungkin dengan modul lama:

1. `SizeProduct` untuk model `size.product`
2. `perizinan_bpom` Selection saja (tanpa field Char ganda)
3. Controller tetap kosong
4. Stub `action_*_report` **tetap ada** (view lama mungkin memanggilnya)
5. Access tetap lewat `get_view` seperti modul lama (tanpa AccessError baru)
6. `account.move.brand_id` compute tersimpan (pengganti related one2many)
7. Dependensi **dikembalikan** ke daftar modul lama
8. Kode comment warehouse dibersihkan; API reconcile lama tetap dipakai

## Install

Baca `CARA_INSTALL.txt` — **jangan timpa** `views/` dan `security/` milik Anda.
