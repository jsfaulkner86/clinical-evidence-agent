import httpx

NCBI_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

def search_pubmed(terms: list[str], days_back: int = 14, max_results: int = 20) -> list[dict]:
    """Search PubMed for recent articles matching terms."""
    from datetime import datetime, timedelta
    since = (datetime.now() - timedelta(days=days_back)).strftime("%Y/%m/%d")
    query = " AND ".join(f'"{t}"' for t in terms)
    search_resp = httpx.get(
        f"{NCBI_BASE}/esearch.fcgi",
        params={"db": "pubmed", "term": query, "retmax": max_results,
                "mindate": since, "datetype": "pdat", "retmode": "json"},
        timeout=20,
    )
    ids = search_resp.json().get("esearchresult", {}).get("idlist", [])
    if not ids:
        return []
    summary_resp = httpx.get(
        f"{NCBI_BASE}/esummary.fcgi",
        params={"db": "pubmed", "id": ",".join(ids), "retmode": "json"},
        timeout=20,
    )
    result = summary_resp.json().get("result", {})
    return [result[uid] for uid in ids if uid in result]
