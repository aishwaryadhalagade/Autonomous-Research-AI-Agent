import os
from dotenv import load_dotenv

from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

from tools import search_web
from scraper import scrape_website
from prompts import research_prompt

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4",
    temperature=0
)


def run_research(topic):

    # Step 1 Search
    urls = search_web(topic)

    all_text = ""

    # Step 2 Scrape
    for url in urls:
        content = scrape_website(url)
        all_text += content

    # Step 3 Generate Report

    prompt = research_prompt.format(topic=topic)

    final_prompt = f"""
    Research Topic:
    {topic}

    Collected Information:
    {all_text}

    {prompt}
    """

    response = llm([HumanMessage(content=final_prompt)])

    return response.content