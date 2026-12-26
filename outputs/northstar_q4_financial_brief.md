# Q4 2026 Synthetic Financial & AI Infrastructure Brief

## 1. Executive Summary

Northstar Meridian Labs grew quarterly synthetic ARR to $48.6M in Q4 2026, up 34.2% year over year. Enterprise document ingestion workloads accounted for 61% of total compute demand.

Migrating legacy regex PDF scrapers to layout-aware parsing eliminated 94% of broken table citations across internal retrieval pipelines.

## 2. Infrastructure Reliability

Air-gapped document workers processed 142,000 multi-column PDFs and office briefs locally without sending sensitive customer records to external cloud APIs.

Disabling OCR on digital-born PDFs cut median p95 latency from 4.8 seconds per page down to 0.42 seconds per page while keeping RAM flat under 1.4 GB.

## 3. Segment Revenue Breakdown (Q4 2026 vs Q4 2025)

| Business Segment | Q4 2025 ($M) | Q4 2026 ($M) | YoY Growth | Gross Margin |
| --- | --- | --- | --- | --- |
| Cloud Ingestion Engine | 16.4 | 23.1 | +40.9% | 81.2% |
| Air-Gapped On-Prem Suite | 11.2 | 15.4 | +37.5% | 86.4% |
| RAG Evaluation Toolkit | 5.1 | 6.8 | +33.3% | 79.0% |
| Advisory & Training | 3.5 | 3.3 | -5.7% | 64.5% |
| Total Consolidated | 36.2 | 48.6 | +34.2% | 81.3% |

## 4. Retrieval Quality & Chunking Governance

Naive Markdown splitting flattened level-3 headings and mixed running page footers into vector embeddings, dropping table recall to 41%.

Switching to structured DoclingDocument JSON with HybridChunker preserved table rows atomically, stripped PAGE_HEADER and PAGE_FOOTER labels, and raised table citation recall to 96.4%.