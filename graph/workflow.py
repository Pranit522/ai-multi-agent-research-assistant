from agents.research_agent import research_agent
from agents.summarizer_agent import summarizer_agent
from agents.validator_agent import validator_agent

from tools.search_tool import search_web
from tools.rag_tool import get_rag_data

def run_workflow(query):

    # Step 1: Tools
    search_data = search_web(query)
    rag_data = get_rag_data(query)

    combined = search_data + "\n" + rag_data

    # Step 2: Agents
    research = research_agent(query, combined)
    summary = summarizer_agent(research)
    final = validator_agent(summary)

    return final