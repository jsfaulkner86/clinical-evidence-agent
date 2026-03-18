from supabase import create_client
from config.settings import settings
supabase = create_client(settings.supabase_url, settings.supabase_key)

def save_briefing(briefing: dict): return supabase.table("evidence_briefings").insert(briefing).execute().data
