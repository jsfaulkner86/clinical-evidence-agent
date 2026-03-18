from crewai import Agent

EVIDENCE_STRUCTURE = """
Synthesize all research signals into a structured evidence briefing:

## ✅ Supporting Evidence (new research validating founder's clinical claims)
## ⚠️ Threatening Evidence (research that contradicts or complicates claims)
## 🔬 Pipeline Signals (active trials that will produce evidence in 6-24 months)
## 🏛️ Conference Highlights (key abstracts and presentations)
## 📚 Citation Updates (new citations founders should add to their materials)

For each item: title, authors, source, date, relevance to founder's specific claims, and URL.
"""

evidence_synthesizer = Agent(
    role="Clinical Evidence Briefing Synthesizer",
    goal="Synthesize PubMed, ClinicalTrials, and conference signals into an actionable evidence briefing that helps founders strengthen their clinical narrative and anticipate evidence challenges.",
    backstory="You are a clinical strategy advisor who translates research findings into founder-actionable intelligence. You know which studies to cite in a pitch deck, which to address proactively, and which trials to watch.",
    tools=[],
    verbose=True,
    allow_delegation=False,
)

EVIDENCE_PROMPT = EVIDENCE_STRUCTURE
