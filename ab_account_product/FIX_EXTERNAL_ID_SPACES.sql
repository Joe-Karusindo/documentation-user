-- ============================================================
-- Diagnosa lanjutan: External IDs cannot contain spaces
-- (ir_model_data & ir_model_fields LIKE '% %' sudah 0 rows)
-- ============================================================

-- 1) Whitespace lain (tab/newline), bukan hanya spasi biasa
SELECT id, module, name
FROM ir_model_data
WHERE name ~ '\s' OR module ~ '\s';

SELECT id, model, name, state
FROM ir_model_fields
WHERE name ~ '\s';

-- 2) Model teknis / nama model ber-spasi
SELECT id, model, name
FROM ir_model
WHERE model LIKE '% %' OR name LIKE '% %' OR model ~ '\s';

-- 3) Technical name modul ber-spasi
SELECT id, name, state
FROM ir_module_module
WHERE name LIKE '% %' OR name ~ '\s';

-- 4) Field invalid (bukan hanya spasi)
SELECT id, model, name, state, ttype
FROM ir_model_fields
WHERE name !~ '^[a-zA-Z0-9_]+$'
ORDER BY model, name;

-- 5) External ID invalid
SELECT id, module, name, model
FROM ir_model_data
WHERE name !~ '^[A-Za-z0-9_]+$' OR module !~ '^[A-Za-z0-9_]+$'
ORDER BY module, name
LIMIT 100;
