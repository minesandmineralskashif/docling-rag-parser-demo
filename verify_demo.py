#!/usr/bin/env python3
"""Automated 8-check verification suite for docling-rag-parser-demo."""
import json
from pathlib import Path
from parser_pipeline import run_all, parse_pdf_docling_builtin, DOCS

def main():
    res = run_all("builtin")
    totals = res["totals"]
    naive = res["naive_pdf"]
    checks = []

    def add(name: str, ok: bool, detail: str):
        checks.append({"check": name, "pass": bool(ok), "detail": detail})
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}: {detail}")

    add("1. Multi-format ingestion (PDF, DOCX, HTML)", totals["documents_parsed"] == 3, f"{totals['documents_parsed']}/3 real synthetic docs parsed")
    add("2. Unified DoclingDocument v2 schema", all(d["docling_document"]["schema_name"] == "DoclingDocument" for d in res["documents"]), "All 3 docs emit DoclingDocument JSON")
    add("3. Naive PDF fails table structure", naive["valid_markdown_tables"] == 0, f"Naive valid tables = {naive['valid_markdown_tables']}")
    add("4. Docling preserves all 3 tables cleanly", totals["valid_tables_preserved"] == 3, f"Structured valid Markdown/JSON tables = {totals['valid_tables_preserved']}")
    add("5. Naive PDF leaks header/footer furniture", naive["furniture_leaks"] >= 4, f"Naive leaked {naive['furniture_leaks']} running header/footer lines")
    add("6. Docling strips 100% of furniture before RAG", totals["docling_furniture_stripped"] >= 6 and totals["docling_chunk_leaks"] == 0, f"Stripped {totals['docling_furniture_stripped']} furniture nodes, 0 leaks in {totals['rag_chunks_ready']} RAG chunks")
    add("7. HybridChunker preserves section breadcrumbs", all(len(c["breadcrumbs"]) == 2 for d in res["documents"] for c in d["chunks"]), f"{totals['rag_chunks_ready']} chunks carry [Document, Section] breadcrumbs")

    guard_ok = False
    try:
        parse_pdf_docling_builtin(DOCS / "northstar_q4_financial_brief.pdf", do_ocr=False, max_num_pages=1)
    except ValueError as exc:
        guard_ok = "Page guard triggered" in str(exc)
    add("8. Trap #1 page-limit guard blocks oversized PDFs", guard_ok, "max_num_pages guard cleanly rejected 2-page PDF when cap=1")

    passed = sum(1 for c in checks if c["pass"])
    report = {"passed": passed, "total": len(checks), "all_pass": passed == len(checks), "checks": checks}
    Path(__file__).parent.joinpath("outputs/verification_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nSUMMARY: {passed}/{len(checks)} CHECKS PASSED")
    if passed != len(checks):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
