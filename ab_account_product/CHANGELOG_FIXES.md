# Account Product — perbaikan Odoo 16

Modul teknis: `ab_account_product`  
Versi: `16.0.1.0.0`

## Perbaikan poin 1–8

1. **product_model.py** — class `size.product` diganti menjadi `SizeProduct` (sebelumnya salah nama `LocalImport`).
2. **product_template.py** — `perizinan_bpom` hanya Selection (field Char ganda dihapus); field CAS/E-Was tidak diduplikasi.
3. **Controller & demo** — dihapus (mati/kosong); tidak dimuat di manifest.
4. **Stub kosong** — `action_*_report` yang hanya `pass` dihapus.
5. **Access control** — group security + `ir.model.access` untuk master baru; mixin UI `get_view` + **AccessError server-side** pada create/write/unlink `product.template` / `product.product`. Quant/lot hanya dikunci di UI agar proses stok otomatis tidak putus.
6. **account.move.brand_id** — diganti compute tersimpan: brand di-set hanya jika semua line punya brand yang sama.
7. **Dependensi** — dipangkas ke modul yang dipakai kode. Tambahkan lagi di manifest jika view lama Anda membutuhkannya.
8. **Kode mati** — seluruh blok warehouse/comment lama dibersihkan.

## Catatan instalasi

1. Salin folder `ab_account_product` ke addons path Odoo 16.
2. Pastikan `ab_base` (model `product.brand`, field `catalog_no` / `grade` / `size` / `brand_id` di product) dan `account_reconcile_oca` terpasang.
3. Update Apps list → Upgrade / Install **Account Product**.
4. Assign group di Settings → Users:
   - Create/Delete Master Product
   - Edit Master Product
   - Create/Edit/Delete Product Variant
   - Inventory Adjustments Access
   - Edit/Delete Master Lot/Serial

## API Odoo 16

- `_prepare_reconciliation_move_line` diganti `_prepare_move_line_default_vals` pada bank statement line.
- Expiry lot memakai `lot_id.expiration_date` (`product_expiry`).
