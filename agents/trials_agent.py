from crewai import Agent
from tools.clinical_trials_tool import search_trials

trials_agent = Agent(
    role="Clinical Trials Intelligence Monitor",
    goal="Track active and recently completed clinical trials related to each founder's indication and product category. Flag competitor trials, new evidence pipelines, and trials that strengthen or weaken the founder's clinical positioning.",
    backstory="You monitor ClinicalTrials.gov for competitive intelligence and evidence pipeline signals in women's health. A competitor completing a Phase 2 RCT is as important as a product launch.",
    tools=[search_trials],
    verbose=True,
    allow_delegation=False,
)
