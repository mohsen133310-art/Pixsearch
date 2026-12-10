import os
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from ddgs import DDGS

app = FastAPI(title="PixSearch DDGS", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://pixsearch.mkwrwsha83.workers.dev"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"ok": True, "service": "PixSearch DDGS"}

@app.get("/search")
def search(q: str = Query(..., min_length=1, max_length=300)):
    try:
        rows = DDGS(timeout=12).text(
            q,
            max_results=10,
            backend="auto",
            region="wt-wt",
            safesearch="moderate",
        )
        results = []
        for row in rows or []:
            url = row.get("href") or row.get("url") or ""
            if not url.startswith(("http://", "https://")):
                continue
            results.append({
                "title": row.get("title") or url,
                "url": url,
                "content": row.get("body") or row.get("snippet") or "",
            })
        return {"results": results[:10]}
    except Exception:
        return {"error": "Search backends are temporarily unavailable.", "results": []}
