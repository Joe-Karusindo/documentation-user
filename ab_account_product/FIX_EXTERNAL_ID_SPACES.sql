-- ============================================================
-- Fix: "External IDs cannot contain spaces"
-- Jika ir_model_data sudah bersih, cek FIELD yang namanya ber-spasi.
-- Saat Upgrade, Odoo membuat xmlid: field_<model>__<nama_field>
-- Jika nama_field ada spasi → constraint gagal.
-- ============================================================

-- A) Field teknis yang mengandung spasi (penyebab paling sering)
SELECT id, model, name, state, ttype
FROM ir_model_fields
WHERE name LIKE '% %'
ORDER BY model, name;

-- B) Field teknis invalid (karakter selain huruf/angka/underscore)
SELECT id, model, name, state, ttype
FROM ir_model_fields
WHERE name ~ '[^a-zA-Z0-9_]'
ORDER BY model, name;

-- C) External ID yang sudah ber-spasi (biasanya 0 rows)
SELECT id, module, name, model, res_id
FROM ir_model_data
WHERE name LIKE '% %' OR module LIKE '% %'
ORDER BY module, name;

-- D) Setelah review hasil A/B:
-- Opsi 1 (field kosong / tidak dipakai): hapus via UI
--   Settings → Technical → Database Structure → Fields
-- Opsi 2 (rename lewat SQL — BACKUP DB DULU! contoh):
--   UPDATE ir_model_fields SET name = 'x_private_mobile'
--   WHERE model = 'hr.employee' AND name = 'x_Private mobile';
--   ALTER TABLE hr_employee RENAME COLUMN "x_Private mobile" TO x_private_mobile;
