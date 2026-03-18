from crewai import Agent
from tools.perplexity_tool import research_evidence

conference_agent = Agent(
    role="Conference & Preprint Research Monitor",
    goal="Monitor major women's health conference abstracts (ACOG, SMFM, ASRM, AWHONN), medRxiv/bioRxiv preprints, and FDA advisory committee meetings for emerging evidence relevant to each founder's clinical claims.",
    backstory="Conference abstracts often appear 6-12 months before peer-reviewed publication. You catch these early signals so founders can reference cutting-edge evidence before competitors know it exists.",
    tools=[research_evidence],
    verbose=True,
    allow_delegation=False,
)
