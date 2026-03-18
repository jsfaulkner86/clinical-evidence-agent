from notion_client import Client
from config.settings import settings
notion = Client(auth=settings.notion_api_key)

def push_briefing_to_notion(client_id, founder_name, briefing_text, period):
    page = notion.pages.create(
        parent={"database_id": settings.notion_database_id},
        properties={"Title": {"title": [{"text": {"content": f"Evidence Briefing — {founder_name} — {period}"}}]}, "Client": {"rich_text": [{"text": {"content": client_id}}]}, "Status": {"select": {"name": "New"}}},
        children=[{"object": "block", "type": "paragraph", "paragraph": {"rich_text": [{"type": "text", "text": {"content": briefing_text}}]}}],
    )
    return page["url"]
