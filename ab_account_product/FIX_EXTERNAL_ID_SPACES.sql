-- Jalankan di database Odoo yang error saat Upgrade.
-- 1) Lihat dulu
SELECT id, module, name, model, res_id
FROM ir_model_data
WHERE name LIKE '% %' OR module LIKE '% %'
ORDER BY module, name;

-- 2) Hapus External ID invalid (setelah review hasil SELECT)
-- DELETE FROM ir_model_data WHERE name LIKE '% %' OR module LIKE '% %';

-- 3) Khusus modul ab_account_product (opsional, lebih sempit)
-- DELETE FROM ir_model_data
-- WHERE module = 'ab_account_product' AND (name LIKE '% %' OR module LIKE '% %');
