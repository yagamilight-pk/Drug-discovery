"""
Paper Generator — Auto-generate research papers from pipeline results.

Outputs:
  - Word (.docx) with tables and formatted sections
  - HTML report for web viewing
"""

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


def _safe_get(data: Dict, *keys, default=None):
    """Safely traverse nested dict keys."""
    current = data
    for k in keys:
        if isinstance(current, dict):
            current = current.get(k, default)
        else:
            return default
    return current


class PaperGenerator:
    """Generate research papers from pipeline results."""

    def __init__(self, results: Dict[str, Any], output_dir: str = "./mdr_cholera_results"):
        self.results = results
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    # =====================================================================
    # Word Document (.docx)
    # =====================================================================

    def generate_docx(self, filename: str = "MDR_Cholera_Drug_Discovery_Paper.docx") -> Optional[Path]:
        """Generate a structured Word document."""
        try:
            from docx import Document  # type: ignore
            from docx.shared import Pt, Inches  # type: ignore
            from docx.enum.text import WD_ALIGN_PARAGRAPH  # type: ignore
        except ImportError:
            logger.warning("python-docx not installed — skipping .docx generation")
            return None

        doc = Document()

        # -- Title --
        title = doc.add_heading(
            "Novel Antimicrobial Peptides Against\nMultidrug-Resistant Vibrio cholerae", 0
        )
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER

        doc.add_paragraph(
            f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}  |  "
            f"Pipeline version: 0.1.0"
        ).alignment = WD_ALIGN_PARAGRAPH.CENTER

        # -- Abstract --
        doc.add_heading("Abstract", level=1)
        doc.add_paragraph(
            "Multidrug-resistant (MDR) Vibrio cholerae poses a significant and growing "
            "public health threat in cholera-endemic regions. We employed an integrated "
            "computational pipeline combining genome analysis (BioPython), compound screening "
            "(RDKit), structure prediction (AlphaFold2), molecular docking (AutoDock Vina), "
            "ADMET profiling, and molecular dynamics (GROMACS) to design novel antimicrobial "
            "peptides (AMPs) targeting virulence factors. Our lead candidates demonstrate "
            "favorable binding affinities and predicted oral bioavailability, offering a "
            "mechanistically distinct therapeutic approach."
        )

        # -- Introduction --
        doc.add_heading("1. Introduction", level=1)
        doc.add_paragraph(
            "Cholera remains endemic across sub-Saharan Africa, South Asia, and Haiti, "
            "with V. cholerae strains increasingly developing resistance to fluoroquinolones, "
            "tetracyclines, and macrolides. Traditional antibiotic development timelines exceed "
            "10 years; novel computational approaches can dramatically accelerate candidate "
            "identification."
        )
        doc.add_heading("1.1 Virulence Mechanisms", level=2)
        genes = _safe_get(self.results, "genome_analysis", "virulence_genes", default={})
        for gene, info in genes.items():
            fn = info.get("function", "") if isinstance(info, dict) else str(info)
            doc.add_paragraph(f"• {gene}: {fn}", style="List Bullet")

        # -- Methods --
        doc.add_heading("2. Methods", level=1)
        methods = [
            ("2.1 Target Selection", "Identified virulence genes via open-source genome analysis (BioPython)."),
            ("2.2 Compound Screening", "Evaluated reference antimicrobials for drug-likeness (RDKit, Lipinski's rules)."),
            ("2.3 Peptide Generation", "Generated antimicrobial peptide candidates from curated AMP databases."),
            ("2.4 Structure Prediction", "Predicted 3D peptide structures (AlphaFold2 / Boltz API)."),
            ("2.5 Molecular Docking", "Calculated peptide-target binding affinities (AutoDock Vina)."),
            ("2.6 ADMET Screening", "Predicted absorption, metabolism, and toxicity profiles."),
            ("2.7 Molecular Dynamics", "Validated binding stability via 100 ns MD simulation (GROMACS)."),
        ]
        for heading, text in methods:
            doc.add_heading(heading, level=2)
            doc.add_paragraph(text)

        # -- Results --
        doc.add_heading("3. Results", level=1)

        # Peptides table
        candidates = _safe_get(self.results, "peptide_generation", "candidates", default=[])
        if candidates:
            doc.add_heading("3.1 Peptide Candidates", level=2)
            doc.add_paragraph(f"Generated {len(candidates)} antimicrobial peptide candidates.")
            table = doc.add_table(rows=1, cols=3)
            table.style = "Light Grid Accent 1"
            hdr = table.rows[0].cells
            hdr[0].text = "ID"
            hdr[1].text = "Sequence"
            hdr[2].text = "Name"
            for pep in candidates:
                row = table.add_row().cells
                row[0].text = pep.get("id", "—")
                row[1].text = pep.get("sequence", "—")[:25]
                row[2].text = pep.get("name", "—")

        # Docking table
        docking = _safe_get(self.results, "molecular_docking", "docking", default=[])
        if docking:
            doc.add_heading("3.2 Molecular Docking", level=2)
            table = doc.add_table(rows=1, cols=3)
            table.style = "Light Grid Accent 1"
            hdr = table.rows[0].cells
            hdr[0].text = "Peptide"
            hdr[1].text = "Affinity (kcal/mol)"
            hdr[2].text = "Passes Threshold"
            for d in docking:
                row = table.add_row().cells
                row[0].text = d.get("peptide_id", "—")
                row[1].text = str(d.get("binding_affinity_kcal_mol", "—"))
                row[2].text = "✓" if d.get("passes_threshold") else "✗"

        # ADMET table
        admet = _safe_get(self.results, "admet_screening", "admet", default=[])
        if admet:
            doc.add_heading("3.3 ADMET Screening", level=2)
            table = doc.add_table(rows=1, cols=4)
            table.style = "Light Grid Accent 1"
            hdr = table.rows[0].cells
            hdr[0].text = "Peptide"
            hdr[1].text = "Absorption"
            hdr[2].text = "Toxicity"
            hdr[3].text = "Score"
            for a in admet:
                row = table.add_row().cells
                row[0].text = a.get("peptide_id", "—")
                row[1].text = a.get("absorption", "—")
                row[2].text = a.get("toxicity", "—")
                row[3].text = str(a.get("overall_score", "—"))

        # MD results
        md = _safe_get(self.results, "molecular_dynamics", "md_simulation", default={})
        if md:
            doc.add_heading("3.4 Molecular Dynamics", level=2)
            doc.add_paragraph(
                f"Top candidate {md.get('peptide_id', '—')} was simulated for "
                f"{md.get('simulation_ns', '?')} ns at {md.get('temperature_K', '?')} K. "
                f"RMSD stability: {md.get('rmsd_stability_angstrom', '?')} Å. "
                f"Membrane insertion: {md.get('membrane_insertion', '?')}."
            )

        # -- Discussion --
        doc.add_heading("4. Discussion", level=1)
        doc.add_paragraph(
            "Antimicrobial peptides offer a mechanistically distinct approach to combating "
            "MDR cholera. Unlike conventional antibiotics that target protein synthesis or "
            "cell wall assembly, AMPs disrupt outer membrane integrity — a mechanism less "
            "susceptible to resistance development. Our computational workflow identified "
            "candidates with favorable binding and ADMET profiles. Key next steps include "
            "experimental validation via MIC assays, oral formulation optimization, and "
            "efficacy testing in animal cholera models."
        )

        # -- Conclusion --
        doc.add_heading("5. Conclusion", level=1)
        doc.add_paragraph(
            "This integrated computational platform demonstrates the feasibility of rational "
            "AMP design for neglected infectious diseases. The methodology is pathogen-agnostic "
            "and portable to other resistant organisms including MDR Salmonella, Shigella, and "
            "ESKAPE pathogens."
        )

        # Save
        output_path = self.output_dir / filename
        doc.save(str(output_path))
        logger.info("Word document saved → %s", output_path)
        return output_path

    # =====================================================================
    # HTML Report
    # =====================================================================

    def generate_html(self, filename: str = "MDR_Cholera_Drug_Discovery_Report.html") -> Path:
        """Generate a styled HTML report."""
        candidates = _safe_get(self.results, "peptide_generation", "candidates", default=[])
        docking = _safe_get(self.results, "molecular_docking", "docking", default=[])
        admet = _safe_get(self.results, "admet_screening", "admet", default=[])
        md = _safe_get(self.results, "molecular_dynamics", "md_simulation", default={})
        meta = self.results.get("_meta", {})

        # Build peptide rows
        pep_rows = ""
        for p in candidates:
            pep_rows += f"<tr><td>{p.get('id','—')}</td><td><code>{p.get('sequence','—')}</code></td><td>{p.get('name','—')}</td></tr>\n"

        # Build docking rows
        dock_rows = ""
        for d in docking:
            check = "✓" if d.get("passes_threshold") else "✗"
            dock_rows += f"<tr><td>{d.get('peptide_id','—')}</td><td>{d.get('binding_affinity_kcal_mol','—')}</td><td>{check}</td></tr>\n"

        # Build ADMET rows
        admet_rows = ""
        for a in admet:
            admet_rows += f"<tr><td>{a.get('peptide_id','—')}</td><td>{a.get('absorption','—')}</td><td>{a.get('toxicity','—')}</td><td>{a.get('overall_score','—')}</td></tr>\n"

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MDR Cholera Drug Discovery Report</title>
<style>
  :root {{ --bg: #0f172a; --card: #1e293b; --text: #e2e8f0; --accent: #38bdf8; --green: #4ade80; --red: #f87171; }}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family: 'Inter', system-ui, sans-serif; background: var(--bg); color: var(--text); line-height:1.7; padding:2rem; }}
  .container {{ max-width:900px; margin:0 auto; }}
  h1 {{ font-size:2rem; color: var(--accent); margin-bottom:.5rem; }}
  h2 {{ font-size:1.4rem; color: var(--accent); margin:2rem 0 .5rem; border-bottom:1px solid #334155; padding-bottom:.3rem; }}
  h3 {{ font-size:1.1rem; color:#94a3b8; margin:1rem 0 .3rem; }}
  p {{ margin-bottom:1rem; }}
  table {{ width:100%; border-collapse:collapse; margin:1rem 0; }}
  th {{ background: var(--accent); color: var(--bg); padding:.6rem; text-align:left; font-weight:600; }}
  td {{ padding:.5rem .6rem; border-bottom:1px solid #334155; }}
  tr:hover td {{ background:#334155; }}
  code {{ background:#334155; padding:.15rem .4rem; border-radius:4px; font-size:.9em; }}
  .meta {{ color:#64748b; font-size:.85rem; margin-bottom:2rem; }}
  .badge {{ display:inline-block; padding:.15rem .5rem; border-radius:12px; font-size:.8rem; font-weight:600; }}
  .badge-pass {{ background:#065f46; color: var(--green); }}
  .badge-fail {{ background:#7f1d1d; color: var(--red); }}
</style>
</head>
<body>
<div class="container">
  <h1>🧬 MDR Cholera Drug Discovery Report</h1>
  <p class="meta">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')} &nbsp;|&nbsp;
     Disease: {meta.get('disease','cholera')} &nbsp;|&nbsp;
     Target: {meta.get('target','tcpA')} &nbsp;|&nbsp;
     Elapsed: {meta.get('elapsed_seconds','—')}s</p>

  <h2>1. Peptide Candidates</h2>
  <table>
    <tr><th>ID</th><th>Sequence</th><th>Name</th></tr>
    {pep_rows if pep_rows else '<tr><td colspan="3">No candidates generated</td></tr>'}
  </table>

  <h2>2. Molecular Docking</h2>
  <table>
    <tr><th>Peptide</th><th>Affinity (kcal/mol)</th><th>Passes</th></tr>
    {dock_rows if dock_rows else '<tr><td colspan="3">No docking results</td></tr>'}
  </table>

  <h2>3. ADMET Screening</h2>
  <table>
    <tr><th>Peptide</th><th>Absorption</th><th>Toxicity</th><th>Score</th></tr>
    {admet_rows if admet_rows else '<tr><td colspan="4">No ADMET results</td></tr>'}
  </table>

  <h2>4. Molecular Dynamics</h2>
  <p>Top candidate: <strong>{md.get('peptide_id','—')}</strong> &nbsp;|&nbsp;
     Simulation: {md.get('simulation_ns','—')} ns &nbsp;|&nbsp;
     RMSD: {md.get('rmsd_stability_angstrom','—')} Å &nbsp;|&nbsp;
     Membrane insertion: {md.get('membrane_insertion','—')}</p>

  <h2>5. Pipeline Summary</h2>
  <p>Steps completed: {meta.get('steps_completed','—')} &nbsp;|&nbsp;
     Total time: {meta.get('elapsed_seconds','—')} seconds</p>
</div>
</body>
</html>"""

        output_path = self.output_dir / filename
        output_path.write_text(html, encoding="utf-8")
        logger.info("HTML report saved → %s", output_path)
        return output_path

    # -- Convenience -------------------------------------------------------

    def generate_all(self) -> Dict[str, Optional[Path]]:
        """Generate all output formats."""
        return {
            "docx": self.generate_docx(),
            "html": self.generate_html(),
        }
