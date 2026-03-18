from crewai import Agent
from tools.pubmed_tool import search_pubmed

pubmed_agent = Agent(
    role="PubMed Research Monitor",
    goal="Find recent PubMed publications relevant to each founder's clinical claims and indication. Classify each as SUPPORTING, THREATENING, or NEUTRAL to their product's evidence base.",
    backstory="You are a clinical literature specialist who monitors PubMed daily for women's health research. You help founders stay ahead of the evidence landscape so they always cite the most current research.",
    tools=[search_pubmed],
    verbose=True,
    allow_delegation=False,
)
