from __future__ import annotations

import csv
import hashlib
import html
import json
import re
from dataclasses import dataclass
from pathlib import Path

TAG_RE = re.compile(r"<[^>]+>")
SPACE_RE = re.compile(r"\s+")

@dataclass(frozen=True, slots=True)
class Document:
    source: str
    media_type: str
    text: str
    sha256: str

@dataclass(frozen=True, slots=True)
class Chunk:
    index: int
    text: str
    source_sha256: str

class DocumentConverter:
    def convert(self, source: str | Path) -> Document:
        path=Path(source)
        raw=path.read_bytes()
        digest=hashlib.sha256(raw).hexdigest()
        suffix=path.suffix.lower()
        if suffix in {'.txt','.md','.rst','.log'}:
            text=raw.decode('utf-8',errors='replace'); mt='text/plain'
        elif suffix in {'.html','.htm'}:
            decoded=raw.decode('utf-8',errors='replace')
            decoded=re.sub(r'<(script|style)[^>]*>.*?</\\1>',' ',decoded,flags=re.I|re.S)
            text=html.unescape(TAG_RE.sub(' ',decoded)); mt='text/html'
        elif suffix=='.json':
            text=json.dumps(json.loads(raw.decode('utf-8')),ensure_ascii=False,indent=2); mt='application/json'
        elif suffix=='.csv':
            rows=list(csv.reader(raw.decode('utf-8-sig',errors='replace').splitlines()))
            text='\n'.join(' | '.join(row) for row in rows); mt='text/csv'
        else:
            raise ValueError(f'unsupported format: {suffix}. Install or write a parser adapter for binary office/PDF formats.')
        text=SPACE_RE.sub(' ',text).strip()
        return Document(str(path),mt,text,digest)

    def chunks(self, doc: Document, max_chars: int=1200, overlap: int=120) -> list[Chunk]:
        if max_chars < 200 or overlap < 0 or overlap >= max_chars:
            raise ValueError('invalid chunk settings')
        result=[]; start=0; i=0
        while start < len(doc.text):
            end=min(len(doc.text),start+max_chars)
            if end < len(doc.text):
                cut=doc.text.rfind('。',start,end)
                if cut > start+max_chars//2: end=cut+1
            result.append(Chunk(i,doc.text[start:end].strip(),doc.sha256))
            if end==len(doc.text): break
            start=end-overlap; i+=1
        return result
