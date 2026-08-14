# RooomParse

**Enterprise document parsing and normalization for AI/RAG pipelines.**

Version: `0.1.0`

RooomParse is a ROOOMTECH document-processing core that converts heterogeneous business documents into normalized, hash-traceable, RAG-ready text chunks. It is designed to sit in front of RooomRAG/RooomVector or other AI pipelines.

## What it does

- Normalize text-oriented business documents into a common representation
- Parse TXT, Markdown, HTML, JSON and CSV in the current core
- Produce deterministic SHA-256 content hashes for traceability
- Split normalized text into configurable RAG-ready chunks
- Preserve source metadata for downstream audit and retrieval
- Run locally without requiring an external SaaS service

## Why RooomParse

The product focus is not just file conversion. RooomParse is intended to become the governed ingestion layer for enterprise AI: document parsing, provenance, PII controls, policy enforcement, OCR/table extraction adapters, malware scanning hooks and downstream RAG integration can be added without changing the application layer.

## Quick start

Requires Python 3.11+.

```bash
python -m unittest discover -s tests -v
```

Example:

```python
from rooom_parse.core import DocumentConverter

converter = DocumentConverter()
result = converter.convert("sample.md")
print(result.sha256)
print(converter.chunks(result))
```

## Current status

`0.1.0` is an early working core. It is an independent ROOOMTECH implementation and does not claim feature parity with Docling or other document-processing projects. Docling is listed in `THIRD_PARTY_NOTICES.md` as a design/reference project; its source code is not bundled into RooomParse.

## Commercial licensing

ROOOMTECH-authored code is available under the PolyForm Noncommercial License 1.0.0 for permitted noncommercial use. Business, production, commercial-purpose and other uses outside those permissions require a separate paid ROOOMTECH Commercial Software License.

Commercial licensing, implementation, maintenance, private builds, security support and custom development are available from ROOOMTECH.

Contact: `support@rooomtech.com`

See `LICENSE`, `COMMERCIAL_LICENSE.md`, `SECURITY.md`, and `THIRD_PARTY_NOTICES.md`.
