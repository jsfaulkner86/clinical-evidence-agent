from crewai import Crew, Task
from agents.pubmed_agent import pubmed_agent
from agents.trials_agent import trials_agent
from agents.conference_agent import conference_agent
from agents.evidence_synthesizer_agent import evidence_synthesizer, EVIDENCE_PROMPT
from delivery.email_briefing import send_evidence_briefing
from delivery.notion_push import push_briefing_to_notion
from db.supabase_client import save_briefing
from profiles.founder_profiles import FOUNDER_PROFILES
from datetime import datetime

def run_pipeline():
    period = datetime.now().strftime("%B %d, %Y")
    print(f"[ClinicalEvidenceAgent] Starting bi-weekly run — {period}")
    for profile in FOUNDER_PROFILES:
        pubmed_task = Task(
            description=f"Search PubMed for recent research on: {profile['mesh_terms']}. Classify findings relative to claims: {profile['core_clinical_claims']}",
            agent=pubmed_agent,
            expected_output="List of articles with title, journal, date, classification (SUPPORTING/THREATENING/NEUTRAL), and PubMed URL.",
        )
        trials_task = Task(
            description=f"Find active clinical trials for: {profile['indication']}, {profile['product_category']}. Flag competitor trials.",
            agent=trials_agent,
            expected_output="List of relevant trials with NCT ID, title, phase, status, completion date.",
        )
        conf_task = Task(
            description=f"Research recent conference abstracts and preprints for {profile['indication']} from {profile['key_conferences']}.",
            agent=conference_agent,
            expected_output="List of conference/preprint findings with source, date, relevance, and URL.",
        )
        synth_task = Task(
            description=f"Synthesize all evidence for {profile['founder_name']} at {profile['company']}.\nClaims: {profile['core_clinical_claims']}\nStructure:\n{EVIDENCE_PROMPT}",
            agent=evidence_synthesizer,
            expected_output="Structured evidence briefing in HTML format.",
        )
        crew = Crew(agents=[pubmed_agent, trials_agent, conference_agent, evidence_synthesizer], tasks=[pubmed_task, trials_task, conf_task, synth_task], verbose=True)
        briefing = crew.kickoff()
        briefing_str = briefing if isinstance(briefing, str) else str(briefing)
        save_briefing({"client_id": profile["client_id"], "period": period, "briefing": briefing_str})
        push_briefing_to_notion(profile["client_id"], profile["founder_name"], briefing_str, period)
        send_evidence_briefing(profile["email"], profile["founder_name"], briefing_str, period)
    print("[ClinicalEvidenceAgent] Run complete.")

if __name__ == "__main__":
    run_pipeline()
