-- KRONOS ENTERPRISE v5.0 - PASO 4 - Primera tabla - DESDE 0
-- Supabase = Postgres. Esto es Postgres real, compatible con Supabase.
-- [REAL] Tabla folios_enterprise - 1 folio = 1 identidad verificable
CREATE TABLE IF NOT EXISTS folios_enterprise (
  id TEXT PRIMARY KEY,
  folio VARCHAR(50) UNIQUE NOT NULL,
  sha256 CHAR(64) NOT NULL,
  hash_prev CHAR(64) NOT NULL,
  estacion VARCHAR(20) NOT NULL,
  gps VARCHAR(30),
  temp VARCHAR(10),
  firma_humano_51 TEXT,
  firma_ia_49 TEXT,
  sello_rfc3161 TEXT,
  ots_bitcoin TEXT,
  estado VARCHAR(20) DEFAULT 'VERIFIED',
  created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
-- Ejemplo real: tu primer folio de KRMV-MD33
-- INSERT INTO folios_enterprise (id, folio, sha256, hash_prev, estacion) VALUES ('1', 'KRMV-MD33-001', 'ed310f4d6ef20300ba3a7d50b8c30dc24ce2a32024d289726c3a81a45ab24388', '0000000000000000000000000000000000000000000000000000000000000000', 'FABRICA');
