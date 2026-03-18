import resend
from config.settings import settings
resend.api_key = settings.resend_api_key

def send_evidence_briefing(email: str, name: str, html: str, period: str):
    resend.Emails.send({"from": settings.evidence_from_email, "to": email,
        "subject": f"Clinical Evidence Briefing — {period}",
        "html": f"<html><body style='font-family:sans-serif;max-width:700px;margin:auto'><h2 style='color:#1a237e'>🧪 Clinical Evidence Briefing</h2><p>{period} — {name}</p><hr/>{html}<hr/><p style='font-size:12px;color:#999'>The Faulkner Group Advisors</p></body></html>"})
