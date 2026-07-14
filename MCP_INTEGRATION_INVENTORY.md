# MCP & INTEGRATION INVENTORY
## Free Tier / Open Source Only

**Version**: 1.0  
**Last Updated**: 2026-07-13  
**Status**: Ready for implementation  

---

## 📊 INTEGRATION MATRIX

### TIER 1: RESEARCH & LITERATURE (Critical)

#### 1.1 PubMed
```json
{
  "name": "PubMed",
  "type": "API",
  "access": "Free, open",
  "rate_limit": "10 requests/sec",
  "usage": [
    "Background literature search",
    "Identify existing compounds",
    "Generate reference list",
    "Competitive analysis"
  ],
  "endpoint": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/",
  "authentication": "None (API key optional)",
  "python_library": "biopython.Entrez",
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Tasks 01, 02, 08",
  "fallback": "None (critical)"
}
```

#### 1.2 bioRxiv/medRxiv
```json
{
  "name": "bioRxiv/medRxiv (via Crossref)",
  "type": "API",
  "access": "Free, open",
  "rate_limit": "Generous",
  "usage": [
    "Preprint literature search",
    "Recent discoveries",
    "Method validation",
    "Institutional research"
  ],
  "endpoint": "https://api.biorxiv.org/",
  "authentication": "None",
  "python_library": "requests",
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Tasks 01, 02, 08",
  "fallback": "PubMed"
}
```

#### 1.3 ChEMBL
```json
{
  "name": "ChEMBL (Compound Database)",
  "type": "API + Web Interface",
  "access": "Free, open, CC BY-SA 3.0",
  "rate_limit": "Open access",
  "usage": [
    "Compound property lookup",
    "Bioactivity data",
    "MoA (mechanism of action) search",
    "Drug similarity analysis"
  ],
  "endpoint": "https://chembl.gitbook.io/chembl-interface-documentation/",
  "authentication": "None",
  "python_library": "chembl_webresource_client",
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Tasks 01, 05, 08",
  "queries": {
    "find_compounds": "antimicrobial peptides",
    "find_targets": "V. cholerae virulence",
    "find_assays": "bacterial resistance"
  }
}
```

#### 1.4 Open Targets Platform
```json
{
  "name": "Open Targets",
  "type": "API (GraphQL)",
  "access": "Free, open, CC BY 4.0",
  "rate_limit": "Reasonable (check docs)",
  "usage": [
    "Target validation",
    "Genetic evidence",
    "Tractability assessment",
    "Safety flags",
    "Disease associations"
  ],
  "endpoint": "https://platform-api.opentargets.org/graphql",
  "authentication": "None",
  "python_library": "Direct GraphQL queries",
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Tasks 01, 02, 08",
  "example_query": "cholera targets + tcpA association"
}
```

#### 1.5 Clinical Trials Database
```json
{
  "name": "ClinicalTrials.gov",
  "type": "API",
  "access": "Free, public domain",
  "rate_limit": "Reasonable",
  "usage": [
    "Trial phase data",
    "Disease prevalence",
    "Clinical endpoints",
    "Regulatory precedent"
  ],
  "endpoint": "https://clinicaltrials.gov/api/",
  "authentication": "None",
  "python_library": "requests",
  "annual_cost": "$0",
  "tier_1_requirement": false,
  "integration_point": "Tasks 01, 08",
  "fallback": "PubMed alternative"
}
```

#### 1.6 Consensus (Free Tier)
```json
{
  "name": "Consensus",
  "type": "API",
  "access": "Free tier available",
  "rate_limit": "Limited (free tier)",
  "usage": [
    "AI-summarized research",
    "Consensus extraction",
    "Paper abstracts"
  ],
  "endpoint": "https://api.consensus.app/",
  "authentication": "API key (free available)",
  "python_library": "Custom HTTP wrapper",
  "annual_cost": "$0 (free tier)",
  "tier_1_requirement": false,
  "integration_point": "Tasks 01, 02, 08",
  "fallback": "PubMed/bioRxiv"
}
```

---

### TIER 2: COMPUTATION & PREDICTION (Critical)

#### 2.1 Boltz API (Check Free Tier)
```json
{
  "name": "Boltz API",
  "type": "Cloud API",
  "access": "Check if free tier available",
  "rate_limit": "TBD",
  "usage": [
    "Protein structure prediction",
    "Binding affinity prediction",
    "Peptide-protein docking",
    "Alternative: AlphaFold2 local"
  ],
  "endpoint": "https://www.boltz.bio/api/",
  "authentication": "API key",
  "alternative": "AlphaFold2 (local, free, open)",
  "annual_cost": "$0-100? (verify)",
  "tier_1_requirement": true,
  "integration_point": "Task 04",
  "fallback": "AlphaFold2 local (free alternative)",
  "note": "If paid, use local AF2 instead"
}
```

#### 2.2 EDEN by Basecamp Research (Check Free Tier)
```json
{
  "name": "EDEN (Antimicrobial Peptide Generation)",
  "type": "Cloud API",
  "access": "Check if free tier available",
  "rate_limit": "TBD",
  "usage": [
    "Generate antimicrobial peptides",
    "Immunogenicity prediction",
    "Alternative: Gemini-based generation"
  ],
  "endpoint": "https://mcp-public.basecamp-research.com/mcp",
  "authentication": "API key",
  "alternative": "Claude/Gemini text generation",
  "annual_cost": "$0-? (verify)",
  "tier_1_requirement": true,
  "integration_point": "Task 03",
  "fallback": "LLM-based generation (Gemini/Claude)"
}
```

#### 2.3 Inductive Bio (Check Free Tier)
```json
{
  "name": "Inductive Bio (ADMET Prediction)",
  "type": "Cloud API",
  "access": "Check if free tier available",
  "rate_limit": "TBD",
  "usage": [
    "ADMET property prediction",
    "Absorption prediction",
    "Toxicity screening",
    "Alternative: RDKit + LLM"
  ],
  "endpoint": "https://api.inductive.bio/",
  "authentication": "API key",
  "alternative": "RDKit calculations + Claude analysis",
  "annual_cost": "$0-? (verify)",
  "tier_1_requirement": true,
  "integration_point": "Task 06",
  "fallback": "RDKit + LLM reasoning (free)"
}
```

#### 2.4 LatchBio (Check Free Tier)
```json
{
  "name": "LatchBio (Workflow Orchestration)",
  "type": "Platform",
  "access": "Free tier available",
  "rate_limit": "Limited for free",
  "usage": [
    "Coordinate bioinformatics workflows",
    "Chain multiple tools",
    "Monitor job status",
    "Alternative: Local execution"
  ],
  "endpoint": "https://www.latch.bio/",
  "authentication": "Account + API key",
  "alternative": "Run locally or via Antigravity",
  "annual_cost": "$0 (free tier)",
  "tier_1_requirement": false,
  "integration_point": "Workflow orchestration",
  "fallback": "Direct local execution"
}
```

---

### TIER 3: LOCAL COMPUTATION (Critical - Free & Open)

#### 3.1 RDKit
```json
{
  "name": "RDKit",
  "type": "Open Source Python Library",
  "license": "BSD",
  "access": "GitHub: rdkit/rdkit",
  "installation": "pip install rdkit",
  "usage": [
    "Molecular property calculation",
    "Lipinski rule verification",
    "Compound similarity",
    "SMILES parsing"
  ],
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Tasks 02, 03, 06",
  "dependencies": "Python 3.8+"
}
```

#### 3.2 BioPython
```json
{
  "name": "BioPython",
  "type": "Open Source Python Library",
  "license": "Biopython license (BSD-like)",
  "access": "GitHub: biopython/biopython",
  "installation": "pip install biopython",
  "usage": [
    "Sequence parsing (FASTA)",
    "Genome annotation",
    "PubMed data retrieval",
    "Protein structure handling"
  ],
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Tasks 01, 02, 03",
  "dependencies": "Python 3.8+"
}
```

#### 3.3 AlphaFold2 (Local)
```json
{
  "name": "AlphaFold2 (ColabFold variant)",
  "type": "Open Source, Local Execution",
  "license": "Apache 2.0",
  "access": "GitHub: sokrypton/ColabFold",
  "installation": "pip install colabfold",
  "usage": [
    "Protein structure prediction",
    "Peptide structure prediction",
    "pLDDT confidence scoring",
    "PDB file generation"
  ],
  "requirements": {
    "memory_gb": 12,
    "gpu_optional": true,
    "cpu_only_possible": true,
    "time_per_structure": "2-5 min (GPU), 20-30 min (CPU)"
  },
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Task 04",
  "note": "Can run on GPU or CPU (slower)"
}
```

#### 3.4 AutoDock Vina
```json
{
  "name": "AutoDock Vina",
  "type": "Open Source, Local Execution",
  "license": "Apache 2.0",
  "access": "GitHub: ccsb-scripps/AutoDock-Vina",
  "installation": "Download from website",
  "usage": [
    "Molecular docking",
    "Binding affinity prediction",
    "Pose generation",
    "RMSD calculation"
  ],
  "requirements": {
    "cpu_cores": 4,
    "memory_gb": 4,
    "time_per_docking": "1-5 min"
  },
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Task 05",
  "python_wrapper": "mgltools or subprocess"
}
```

#### 3.5 GROMACS
```json
{
  "name": "GROMACS (Molecular Dynamics)",
  "type": "Open Source, Local Execution",
  "license": "LGPL",
  "access": "GitHub: gromacs/gromacs",
  "installation": "conda install gromacs",
  "usage": [
    "Molecular dynamics simulation",
    "Trajectory analysis",
    "Stability assessment",
    "Hydrogen bond analysis"
  ],
  "requirements": {
    "cpu_cores": 4,
    "memory_gb": 8,
    "time_per_100ns": "30-60 min"
  },
  "annual_cost": "$0",
  "tier_1_requirement": false,
  "integration_point": "Task 07 (optional)",
  "note": "Can run async, high computational load"
}
```

#### 3.6 Galaxy (Workflow Platform)
```json
{
  "name": "Galaxy",
  "type": "Open Source, Self-Hosted or Public",
  "license": "AGPL",
  "access": "GitHub: galaxyproject/galaxy",
  "installation": "Docker or local setup",
  "usage": [
    "Visual workflow orchestration",
    "Tool chaining",
    "History tracking",
    "Reproducibility management"
  ],
  "annual_cost": "$0 (self-hosted)",
  "tier_1_requirement": false,
  "integration_point": "Optional workflow UI",
  "alternative": "Antigravity tasks (more seamless)"
}
```

---

### TIER 4: STORAGE & DATA (Critical)

#### 4.1 Firebase (Free Tier)
```json
{
  "name": "Firebase (Google Cloud)",
  "type": "Backend-as-a-Service",
  "components": [
    "Firestore (Database)",
    "Firebase Storage (File storage)",
    "Realtime Database"
  ],
  "free_tier": {
    "firestore_storage": "1 GB",
    "storage": "5 GB",
    "reads_per_day": 50000,
    "writes_per_day": 20000,
    "deletes_per_day": 20000,
    "concurrent_connections": 100
  },
  "usage": [
    "Store pipeline state",
    "User preferences",
    "Results metadata",
    "PDB structure files",
    "Generated papers"
  ],
  "authentication": "Firebase Admin SDK",
  "python_library": "firebase-admin",
  "annual_cost": "$0 (free tier)",
  "tier_1_requirement": true,
  "integration_point": "All tasks (central data store)",
  "scaling": "If needed, pay per use ($0.06/100K reads)"
}
```

#### 4.2 Google Drive (Free Tier)
```json
{
  "name": "Google Drive",
  "type": "Cloud Storage",
  "free_tier": {
    "storage": "15 GB",
    "sharing": "Unlimited",
    "api_calls": "1000/100 sec (per user)"
  },
  "usage": [
    "Backup of all pipeline results",
    "Generated papers (.docx, .pdf)",
    "Research notes & files",
    "Shared folders for collaboration"
  ],
  "authentication": "Google OAuth 2.0",
  "python_library": "google-auth, google-api-python-client",
  "annual_cost": "$0 (free tier)",
  "tier_1_requirement": true,
  "integration_point": "Paper export, file storage, backup",
  "scaling": "100GB = $1.99/month (cheap)"
}
```

#### 4.3 Local SQLite
```json
{
  "name": "SQLite (Local Database)",
  "type": "Local SQL Database",
  "installation": "Built-in to Python",
  "usage": [
    "Audit log (complete history)",
    "Caching",
    "Intermediate results",
    "Backup & versioning"
  ],
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Local data storage, audit trail",
  "advantages": [
    "No cloud dependency",
    "Full data privacy",
    "Instant access",
    "Unlimited size (disk-dependent)"
  ]
}
```

---

### TIER 5: PRODUCTIVITY & COLLABORATION (Important)

#### 5.1 Google Docs
```json
{
  "name": "Google Docs",
  "type": "Collaborative Document Editor",
  "access": "Free",
  "usage": [
    "Write research paper sections",
    "Collaborative editing",
    "Version history",
    "Export to .docx"
  ],
  "annual_cost": "$0",
  "tier_1_requirement": false,
  "integration_point": "Task 08 (paper writing)",
  "python_integration": "google-docs-api"
}
```

#### 5.2 Google Sheets
```json
{
  "name": "Google Sheets",
  "type": "Collaborative Spreadsheet",
  "access": "Free",
  "usage": [
    "Data tables (peptide properties)",
    "Binding affinity results",
    "ADMET scoring",
    "Collaboration & sharing"
  ],
  "annual_cost": "$0",
  "tier_1_requirement": false,
  "integration_point": "Results visualization, Task 08"
}
```

#### 5.3 Figma (Free Tier)
```json
{
  "name": "Figma",
  "type": "Design & Prototyping",
  "free_tier": {
    "projects": 3,
    "files_per_project": "Unlimited",
    "collaborators": "Unlimited"
  },
  "usage": [
    "Generate scientific figures",
    "Molecular structure visualization",
    "Publication-ready graphics",
    "Protein structure illustrations"
  ],
  "annual_cost": "$0 (free tier)",
  "tier_1_requirement": false,
  "integration_point": "Task 08 (figure generation)",
  "automation": "Figma API for programmatic design"
}
```

#### 5.4 Excalidraw (Open Source)
```json
{
  "name": "Excalidraw",
  "type": "Open Source Drawing Tool",
  "license": "MIT",
  "access": "GitHub: excalidraw/excalidraw",
  "usage": [
    "Hand-drawn style diagrams",
    "Pipeline flowcharts",
    "Mechanism of action illustrations",
    "Publication figures"
  ],
  "installation": "Use online at excalidraw.com or self-host",
  "annual_cost": "$0",
  "tier_1_requirement": false,
  "integration_point": "Paper figures, diagrams"
}
```

#### 5.5 Lucid (Free Tier)
```json
{
  "name": "Lucid (Diagrams, Flowcharts)",
  "type": "Diagramming Platform",
  "free_tier": {
    "documents": "Unlimited",
    "real_time_collaboration": "Yes",
    "storage": "5 MB"
  },
  "usage": [
    "Pipeline workflow diagrams",
    "System architecture",
    "Data flow diagrams"
  ],
  "annual_cost": "$0 (free tier)",
  "tier_1_requirement": false,
  "integration_point": "Documentation, diagrams"
}
```

#### 5.6 Obsidian (Note Taking)
```json
{
  "name": "Obsidian",
  "type": "Local Note-Taking & Knowledge Base",
  "license": "Proprietary (free to use)",
  "usage": [
    "Research notes",
    "Lab notebook",
    "Linking concepts",
    "Knowledge management"
  ],
  "annual_cost": "$0 (core feature)",
  "tier_1_requirement": false,
  "integration_point": "Research documentation, memory",
  "sync": "Manual via Git or paid Obsidian Sync ($4/month)"
}
```

#### 5.7 Notion (Free Tier)
```json
{
  "name": "Notion",
  "type": "All-in-One Workspace",
  "free_tier": {
    "unlimited": "Blocks, database, users",
    "limit": "100MB file uploads"
  },
  "usage": [
    "Project management",
    "Lab notebook",
    "Protocol storage",
    "Task tracking"
  ],
  "annual_cost": "$0 (free tier)",
  "tier_1_requirement": false,
  "integration_point": "Lab notebook, project management"
}
```

---

### TIER 6: CODE & DEVELOPMENT (Critical for Implementation)

#### 6.1 GitHub
```json
{
  "name": "GitHub",
  "type": "Version Control & Repository",
  "access": "Free (public/private repos)",
  "usage": [
    "Code version control",
    "Workflow documentation",
    "Issue tracking",
    "CI/CD automation"
  ],
  "annual_cost": "$0",
  "tier_1_requirement": true,
  "integration_point": "Project repository, documentation"
}
```

#### 6.2 Replit (Free Tier)
```json
{
  "name": "Replit",
  "type": "Online IDE & Deployment",
  "free_tier": {
    "projects": "Unlimited",
    "storage": "50 MB per project",
    "always_on": "No (sleeps)"
  },
  "usage": [
    "Rapid prototyping",
    "Testing code",
    "Small deployments"
  ],
  "annual_cost": "$0 (free tier)",
  "tier_1_requirement": false,
  "integration_point": "Optional: quick testing environment"
}
```

#### 6.3 Vercel (Free Tier)
```json
{
  "name": "Vercel",
  "type": "Frontend Deployment",
  "free_tier": {
    "deployments": "Unlimited",
    "bandwidth": "100 GB/month",
    "serverless_functions": "Yes"
  },
  "usage": [
    "Deploy React frontend",
    "API endpoints",
    "Serverless functions"
  ],
  "annual_cost": "$0 (free tier)",
  "tier_1_requirement": false,
  "integration_point": "Optional: frontend deployment"
}
```

---

## 🔗 INTEGRATION FLOW DIAGRAM

```
┌─ TASK 01: INIT ──────────────────────┐
│ Firebase ✓ | Drive ✓ | LLMs ✓        │
└──────────────────┬────────────────────┘
                   │
┌─ TASK 02: GENOME ANALYSIS ───────────┐
│ PubMed → bioRxiv → ChEMBL            │
│ Open Targets → Clinical Trials        │
└──────────────────┬────────────────────┘
                   │
┌─ TASK 03: PEPTIDE GENERATION ────────┐
│ EDEN (or Gemini) → Validate          │
│ Store in Firestore                    │
└──────────────────┬────────────────────┘
                   │
┌─ TASK 04: STRUCTURE PREDICTION ──────┐
│ Boltz/AlphaFold2 → PDB files         │
│ Upload to Firebase Storage            │
└──────────────────┬────────────────────┘
                   │
┌─ TASK 05: DOCKING ───────────────────┐
│ AutoDock Vina (Local) → Results      │
│ Store in Firestore                    │
└──────────────────┬────────────────────┘
                   │
┌─ TASK 06: ADMET ─────────────────────┐
│ Inductive Bio (or RDKit + Claude)    │
│ Score candidates                      │
└──────────────────┬────────────────────┘
                   │
┌─ TASK 07: MD SIMULATION ─────────────┐
│ GROMACS (Local) → Trajectory         │
│ Analysis (async)                      │
└──────────────────┬────────────────────┘
                   │
┌─ TASK 08: PAPER ─────────────────────┐
│ Claude/Gemini → Draft paper          │
│ Figma → Generate figures              │
│ Google Docs → Collaborative edit     │
│ Export → Drive + Firestore            │
└──────────────────┬────────────────────┘
                   │
        ✓ PIPELINE COMPLETE
        Paper + Data to Drive
```

---

## 🎯 FALLBACK STRATEGY

### If Tier 1 Resource Unavailable:

```json
{
  "peptide_generation": {
    "primary": "EDEN API",
    "fallback_1": "Claude/Gemini text generation",
    "fallback_2": "LLaMA 2 local (open source)"
  },
  "structure_prediction": {
    "primary": "Boltz API",
    "fallback_1": "AlphaFold2 local (free)",
    "fallback_2": "OmegaFold local (free)"
  },
  "admet_prediction": {
    "primary": "Inductive Bio API",
    "fallback_1": "RDKit molecular properties",
    "fallback_2": "Claude reasoning + ADMET heuristics"
  },
  "paper_generation": {
    "primary": "Claude (paid tier)",
    "fallback_1": "Gemini free tier",
    "fallback_2": "LLaMA 2 + manual formatting"
  },
  "literature_search": {
    "primary": "PubMed API",
    "fallback_1": "bioRxiv/medRxiv",
    "fallback_2": "ChEMBL (compound-focused)"
  }
}
```

---

## 📊 QUOTA TRACKING

```json
{
  "daily_limits": {
    "gemini": {
      "requests": 60,
      "tokens": 10000,
      "current_usage": 0
    },
    "claude": {
      "requests": 5,
      "tokens": 3000,
      "current_usage": 0
    },
    "pubmed": {
      "requests_per_sec": 10,
      "daily_limit": "None",
      "current_usage": 0
    },
    "firebase": {
      "reads": 50000,
      "writes": 20000,
      "deletes": 20000,
      "current_usage": {
        "reads": 0,
        "writes": 0,
        "deletes": 0
      }
    },
    "google_drive": {
      "api_calls": "1000/100sec",
      "storage_gb": 15,
      "current_usage": 0
    }
  }
}
```

---

## ✅ VERIFICATION CHECKLIST

- [ ] All free LLM endpoints tested
- [ ] All MCPs with free tier identified
- [ ] Local tools (RDKit, AutoDock, GROMACS) installed
- [ ] Firebase free tier account created
- [ ] Google Drive API enabled
- [ ] API keys stored securely in `.env.local`
- [ ] Fallback chains configured
- [ ] Quota monitoring system active
- [ ] Cost estimation verified ($0 baseline)
- [ ] Documentation complete

---

**END OF MCP INVENTORY**

Next: See `CLAUDE_ENHANCEMENT_SPECS.md` for Antigravity Claude configuration.
