# Docling RAG Parser Demo (`docling-project/docling`)

Companion hands-on demo for our **Docling (`docling-project/docling`)** tutorial video on **AIGeeks**.

Demonstrates how **Docling** (`v2.159.2`, 72K+ GitHub stars, MIT License, LF AI & Data) turns real multi-format business documents (multi-column PDF with financial tables, DOCX compliance memo, HTML technical spec) into a unified **`DoclingDocument`** representation, clean Markdown, and hierarchy-aware RAG chunks — plus live reproductions and fixes for **3 real production traps** reported in `docling-project/docling` issues.

> **100% Synthetic Data:** All sample documents use fictional company **Northstar Meridian Labs** and synthetic benchmark figures. Zero real personal or confidential data.

## Quick Start

```bash
# 1. Generate synthetic PDF, DOCX, and HTML sample documents
python3 generate_samples.py

# 2. Run the side-by-side Naive vs Docling parser benchmark & verification (8/8 checks)
python3 verify_demo.py

# 3. Launch the interactive light-mode Docling Document Parsing Inspector UI
python3 server.py
# Open http://127.0.0.1:8785
```

### Using Native `docling` Engine
```bash
pip install docling
python3 parser_pipeline.py --engine docling
```

## What This Demo Proves

1. **Multi-Format Unified `DoclingDocument` Pipeline:** Parses PDF, DOCX, and HTML into one consistent JSON schema (`texts`, `tables`, `groups`, `furniture`) and clean Markdown.
2. **Side-by-Side Quality Proof (Naive vs Docling):**
   - **Reading Order:** Naive raw PDF extraction interleaves left/right columns; Docling layout analysis preserves column reading order.
   - **Table Structure:** Naive text dumps smash financial rows and columns; Docling preserves row/column cell grids as valid Markdown & JSON tables.
   - **RAG Chunking:** `HybridChunker` keeps section breadcrumbs and strips repeated `PAGE_HEADER` / `PAGE_FOOTER` furniture before embedding.
3. **3 Production Traps & Production-Safe Fixes:**
   - **Trap 1 — Huge PDFs & EasyOCR Memory Spikes** (Issues #1283, #1343): Disable OCR on digital-born PDFs (`do_ocr=False`) and enforce `max_num_pages` + `max_file_size` guards.
   - **Trap 2 — Flat Markdown Headers Breaking Chunking** (Issues #652, #287): Chunk directly on `DoclingDocument` JSON hierarchy with `HybridChunker` instead of regex-splitting raw Markdown.
   - **Trap 3 — Running Headers & Footers Polluting Vector Search** (Issue #1272): Filter out `PAGE_HEADER` and `PAGE_FOOTER` `DocItemLabel` nodes before chunking.

## Official Links
- Repo: https://github.com/docling-project/docling
- Docs: https://docling-project.github.io/docling/
- License: MIT
