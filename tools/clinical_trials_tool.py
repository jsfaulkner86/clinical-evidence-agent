import httpx

CT_API = "https://clinicaltrials.gov/api/v2/studies"

def search_trials(keywords: list[str], status: str = "RECRUITING", max_results: int = 20) -> list[dict]:
    """Search ClinicalTrials.gov for active studies."""
    params = {
        "query.term": " AND ".join(keywords),
        "filter.overallStatus": status,
        "pageSize": max_results,
        "sort": "LastUpdatePostDate:desc",
        "fields": "NCTId,BriefTitle,Condition,InterventionName,Phase,OverallStatus,StartDate,PrimaryCompletionDate",
    }
    response = httpx.get(CT_API, params=params, timeout=20)
    response.raise_for_status()
    return response.json().get("studies", [])
