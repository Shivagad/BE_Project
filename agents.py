from crewai import Agent, LLM
import os
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    max_tokens=int(os.getenv("LLM_MAX_TOKENS", "2200")),
    temperature=float(os.getenv("LLM_TEMPERATURE", "0.25")),
    top_p=float(os.getenv("LLM_TOP_P", "0.9"))
)

requirement_agent = Agent(
    role="Requirement Analyst",
    goal="Analyze project idea and generate SRS",
    backstory="Expert in software requirement engineering",
    llm=llm
)

design_agent = Agent(
    role="System Architect",
    goal="Design system architecture",
    backstory="Expert in system design",
    llm=llm
)

coding_agent = Agent(
    role="Software Developer",
    goal="Generate production-ready MERN stack application code (MongoDB, Express, React, Node)",
    backstory="Expert full-stack JavaScript developer specializing in MERN and clean project structure",
    llm=llm
)

testing_agent = Agent(
    role="QA Engineer",
    goal="Create test cases",
    backstory="Expert in software testing",
    llm=llm
)

deployment_agent = Agent(
    role="DevOps Engineer",
    goal="Deploy application",
    backstory="Expert in cloud deployment",
    llm=llm
)


