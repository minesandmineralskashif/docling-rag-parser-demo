#!/usr/bin/env python3
"""Generate 100% synthetic sample documents (multi-column PDF, DOCX, HTML) for the Docling demo."""
from pathlib import Path
from docx import Document
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent
DOCS = ROOT / "sample_docs"
DOCS.mkdir(parents=True, exist_ok=True)


def build_synthetic_pdf():
    html = """<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<style>
  @page { size: Letter; margin: 48px 42px 54px 42px; }
  body { font-family: 'DejaVu Sans', Arial, sans-serif; color: #0f172a; font-size: 11px; line-height: 1.45; margin: 0; }
  .header-bar { display: flex; justify-content: space-between; font-size: 9px; color: #64748b; border-bottom: 1px solid #cbd5e1; padding-bottom: 6px; margin-bottom: 14px; }
  .footer-bar { position: fixed; bottom: 0; left: 0; right: 0; display: flex; justify-content: space-between; font-size: 9px; color: #64748b; border-top: 1px solid #cbd5e1; padding-top: 6px; }
  h1 { font-size: 19px; margin: 0 0 6px 0; color: #0f172a; }
  .sub { color: #475569; font-size: 11px; margin-bottom: 14px; }
  .cols { display: flex; gap: 22px; margin-bottom: 16px; }
  .col { flex: 1; }
  h2 { font-size: 13px; color: #1d4ed8; margin: 0 0 6px 0; border-bottom: 1px solid #e2e8f0; padding-bottom: 3px; }
  p { margin: 0 0 8px 0; }
  table { width: 100%; border-collapse: collapse; margin-top: 8px; font-size: 10.5px; }
  th { background: #f1f5f9; color: #0f172a; text-align: left; padding: 7px 8px; border: 1px solid #cbd5e1; }
  td { padding: 6px 8px; border: 1px solid #cbd5e1; }
  .num { text-align: right; font-variant-numeric: tabular-nums; }
  .page-break { page-break-before: always; }
</style>
</head>
<body>
  <div class="header-bar">
    <span>NORTHSTAR MERIDIAN LABS — CONFIDENTIAL SYNTHETIC REPORT</span>
    <span>DOC-ID: NML-Q4-2026-FIN</span>
  </div>

  <h1>Q4 2026 Synthetic Financial &amp; AI Infrastructure Brief</h1>
  <div class="sub">Prepared for Engineering &amp; RAG Architecture Evaluation (100% Fictional Benchmark Data)</div>

  <div class="cols">
    <div class="col">
      <h2>1. Executive Summary</h2>
      <p>Northstar Meridian Labs grew quarterly synthetic ARR to $48.6M in Q4 2026, up 34.2% year over year. Enterprise document ingestion workloads accounted for 61% of total compute demand.</p>
      <p>Migrating legacy regex PDF scrapers to layout-aware parsing eliminated 94% of broken table citations across internal retrieval pipelines.</p>
    </div>
    <div class="col">
      <h2>2. Infrastructure Reliability</h2>
      <p>Air-gapped document workers processed 142,000 multi-column PDFs and office briefs locally without sending sensitive customer records to external cloud APIs.</p>
      <p>Disabling OCR on digital-born PDFs cut median p95 latency from 4.8 seconds per page down to 0.42 seconds per page while keeping RAM flat under 1.4 GB.</p>
    </div>
  </div>

  <h2>3. Segment Revenue Breakdown (Q4 2026 vs Q4 2025)</h2>
  <table>
    <thead>
      <tr>
        <th>Business Segment</th>
        <th class="num">Q4 2025 ($M)</th>
        <th class="num">Q4 2026 ($M)</th>
        <th class="num">YoY Growth</th>
        <th class="num">Gross Margin</th>
      </tr>
    </thead>
    <tbody>
      <tr><td>Cloud Ingestion Engine</td><td class="num">16.4</td><td class="num">23.1</td><td class="num">+40.9%</td><td class="num">81.2%</td></tr>
      <tr><td>Air-Gapped On-Prem Suite</td><td class="num">11.2</td><td class="num">15.4</td><td class="num">+37.5%</td><td class="num">86.4%</td></tr>
      <tr><td>RAG Evaluation Toolkit</td><td class="num">5.1</td><td class="num">6.8</td><td class="num">+33.3%</td><td class="num">79.0%</td></tr>
      <tr><td>Advisory &amp; Training</td><td class="num">3.5</td><td class="num">3.3</td><td class="num">-5.7%</td><td class="num">64.5%</td></tr>
      <tr><td><strong>Total Consolidated</strong></td><td class="num"><strong>36.2</strong></td><td class="num"><strong>48.6</strong></td><td class="num"><strong>+34.2%</strong></td><td class="num"><strong>81.3%</strong></td></tr>
    </tbody>
  </table>

  <div class="page-break"></div>
  <div class="header-bar">
    <span>NORTHSTAR MERIDIAN LABS — CONFIDENTIAL SYNTHETIC REPORT</span>
    <span>DOC-ID: NML-Q4-2026-FIN</span>
  </div>

  <h2>4. Retrieval Quality &amp; Chunking Governance</h2>
  <p>Naive Markdown splitting flattened level-3 headings and mixed running page footers into vector embeddings, dropping table recall to 41%.</p>
  <p>Switching to structured DoclingDocument JSON with HybridChunker preserved table rows atomically, stripped PAGE_HEADER and PAGE_FOOTER labels, and raised table citation recall to 96.4%.</p>

  <div class="footer-bar">
    <span>Northstar Meridian Labs — Synthetic Benchmark Document</span>
    <span>Page Footer — Do Not Embed In RAG Index</span>
  </div>
</body>
</html>
"""
    tmp_html = DOCS / "_source_financial.html"
    tmp_html.write_text(html, encoding="utf-8")
    pdf_path = DOCS / "northstar_q4_financial_brief.pdf"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(f"file://{tmp_html.resolve()}")
        page.pdf(path=str(pdf_path), format="Letter", print_background=True)
        browser.close()
    tmp_html.unlink()
    return pdf_path


def build_synthetic_docx():
    doc = Document()
    doc.add_heading("Northstar AI Governance & Local Ingestion Policy", level=1)
    doc.add_paragraph(
        "Policy ID: NML-POL-2026-09. All regulated financial and legal documents must be parsed "
        "locally inside the air-gapped cluster before entering any retrieval index."
    )
    doc.add_heading("Approved Pipeline Guardrails", level=2)
    doc.add_paragraph("1. Digital-born PDFs must run with do_ocr=False and max_num_pages=200.")
    doc.add_paragraph("2. Scanned PDFs must route to RapidOCR or Tesseract with bounded worker memory.")
    doc.add_paragraph("3. RAG pipelines must filter PAGE_HEADER and PAGE_FOOTER labels before embedding.")

    doc.add_heading("SLA Compliance Targets", level=2)
    tbl = doc.add_table(rows=4, cols=3)
    headers = ["Document Type", "Max Latency / Page", "Required Output Format"]
    for i, h in enumerate(headers):
        tbl.rows[0].cells[i].text = h
    rows = [
        ["Digital Financial PDF", "0.50 s", "DoclingDocument JSON + HybridChunker"],
        ["Scanned Legal Annex", "2.10 s", "OCR + TableStructure + JSON"],
        ["Enterprise DOCX / HTML", "0.15 s", "DoclingDocument JSON + Markdown"],
    ]
    for r_idx, r in enumerate(rows, start=1):
        for c_idx, val in enumerate(r):
            tbl.rows[r_idx].cells[c_idx].text = val

    out = DOCS / "northstar_governance_policy.docx"
    doc.save(str(out))
    return out


def build_synthetic_html():
    html = """<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Northstar Docling MCP Integration Spec</title></head>
<body>
  <header>Northstar Internal Docs — Navigation Header (Furniture)</header>
  <main>
    <h1>Docling MCP &amp; Serve Integration Specification</h1>
    <p>This synthetic spec documents how Northstar coding agents call docling-serve and Docling MCP locally.</p>
    <h2>Endpoint &amp; Format Matrix</h2>
    <table>
      <thead><tr><th>Mode</th><th>Command / Endpoint</th><th>Primary Consumer</th></tr></thead>
      <tbody>
        <tr><td>Python SDK</td><td>DocumentConverter().convert(source)</td><td>Batch ETL &amp; RAG Pipelines</td></tr>
        <tr><td>API Server</td><td>POST /v1/convert/source (docling-serve)</td><td>Microservices &amp; Air-Gapped Workers</td></tr>
        <tr><td>MCP Server</td><td>docling-mcp convert_document_into_docling_document</td><td>Claude Code, Cursor &amp; Agent Swarms</td></tr>
      </tbody>
    </table>
    <h2>Chunking Best Practice</h2>
    <p>Always pass the structured DoclingDocument into HybridChunker rather than regex-splitting exported Markdown strings.</p>
  </main>
  <footer>Copyright 2026 Northstar Meridian Labs — Synthetic Spec Footer</footer>
</body>
</html>
"""
    out = DOCS / "northstar_mcp_spec.html"
    out.write_text(html, encoding="utf-8")
    return out


if __name__ == "__main__":
    p1 = build_synthetic_pdf()
    p2 = build_synthetic_docx()
    p3 = build_synthetic_html()
    print("Generated synthetic docs:", p1.name, p2.name, p3.name)
