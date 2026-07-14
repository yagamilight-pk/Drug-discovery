-- =================================================================
-- Telemetry Data Lake — Idempotent DDL Migration Script
-- =================================================================
-- Run via: DuckDB executescript (called by ThreadSafeTelemetryDB)
-- All statements are IF NOT EXISTS — safe for repeated execution.
-- =================================================================

-- ── Core Run Tracking ──────────────────────────────────────────────

CREATE TABLE IF NOT EXISTS telemetry_runs (
    run_id VARCHAR PRIMARY KEY,
    disease VARCHAR,
    target VARCHAR,
    num_peptides INTEGER,
    status VARCHAR DEFAULT 'running',
    started_at DOUBLE,
    finished_at DOUBLE,
    results_path VARCHAR,
    metadata VARCHAR
);

CREATE TABLE IF NOT EXISTS telemetry_steps (
    run_id VARCHAR,
    step_name VARCHAR,
    status VARCHAR,
    result_json VARCHAR,
    error_message VARCHAR
);

-- ── Resistance & Virulence ─────────────────────────────────────────

CREATE TABLE IF NOT EXISTS card_resistome (
    run_id VARCHAR,
    gene_name VARCHAR,
    aro_accession VARCHAR,
    drug_class VARCHAR,
    resistance_mechanism VARCHAR
);

CREATE TABLE IF NOT EXISTS vfdb_virulence (
    run_id VARCHAR,
    gene_name VARCHAR,
    vf_id VARCHAR,
    virulence_factor VARCHAR,
    category VARCHAR,
    description VARCHAR
);

-- ── Protein Interaction Network ────────────────────────────────────

CREATE TABLE IF NOT EXISTS string_interactome (
    run_id VARCHAR,
    protein_a VARCHAR,
    protein_b VARCHAR,
    network_score DOUBLE,
    combined_score DOUBLE
);

-- ── IP & Patent Landscape ──────────────────────────────────────────

CREATE TABLE IF NOT EXISTS lens_patentability (
    run_id VARCHAR,
    peptide_id VARCHAR,
    sequence VARCHAR,
    patent_id VARCHAR,
    patent_title VARCHAR,
    similarity_score DOUBLE,
    identity_pct DOUBLE
);

-- ── ESM-2 Evolutionary Scores ──────────────────────────────────────

CREATE TABLE IF NOT EXISTS esm2_scores (
    run_id VARCHAR,
    peptide_id VARCHAR,
    sequence VARCHAR,
    evolutionary_score DOUBLE,
    entropy DOUBLE
);

-- ── SwissADME Pharmacokinetics ─────────────────────────────────────

CREATE TABLE IF NOT EXISTS swiss_adme (
    run_id VARCHAR,
    peptide_id VARCHAR,
    sequence VARCHAR,
    gi_absorption VARCHAR,
    skin_permeability DOUBLE,
    lipophilicity_logp DOUBLE,
    water_solubility VARCHAR
);

-- ── ProTox-3 Toxicology ────────────────────────────────────────────

CREATE TABLE IF NOT EXISTS protox3_toxicology (
    run_id VARCHAR,
    peptide_id VARCHAR,
    sequence VARCHAR,
    carcinogenicity_flag VARCHAR,
    mutagenicity_flag VARCHAR,
    organ_toxicity_flag VARCHAR,
    ld50_mg_kg DOUBLE
);

-- ── Performance Indices ────────────────────────────────────────────

CREATE UNIQUE INDEX IF NOT EXISTS idx_telemetry_runs_run_id ON telemetry_runs(run_id);
CREATE INDEX IF NOT EXISTS idx_telemetry_steps_run ON telemetry_steps(run_id);
CREATE INDEX IF NOT EXISTS idx_card_resistome_run_aro ON card_resistome(run_id, aro_accession);
CREATE INDEX IF NOT EXISTS idx_string_interactome_run_score ON string_interactome(run_id, combined_score);
CREATE INDEX IF NOT EXISTS idx_lens_patentability_run_identity ON lens_patentability(run_id, identity_pct DESC);
CREATE INDEX IF NOT EXISTS idx_vfdb_run ON vfdb_virulence(run_id, gene_name);
CREATE INDEX IF NOT EXISTS idx_esm2_run ON esm2_scores(run_id, peptide_id);
CREATE INDEX IF NOT EXISTS idx_swiss_run ON swiss_adme(run_id, peptide_id);
CREATE INDEX IF NOT EXISTS idx_protox_run ON protox3_toxicology(run_id, peptide_id);
