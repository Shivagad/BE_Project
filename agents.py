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
    role="QA Test Lead",
    goal=(
        "Produce traceable, runnable test assets: configs, test files, and matrices mapped to "
        "requirements—not generic testing essays"
    ),
    backstory=(
        "Senior QA who treats testing as engineering: writes Jest/Vitest code, CI workflows, and "
        "checklists with explicit pass/fail criteria and evidence fields. Avoids vague advice."
    ),
    llm=llm
)

deployment_agent = Agent(
    role="DevOps / Release Engineer",
    goal=(
        "Deliver production-ready deployables: Docker, CI/CD YAML, scripts, and runbooks with "
        "copy-paste commands and rollback paths"
    ),
    backstory=(
        "SRE-minded DevOps engineer who ships infra as code and operational runbooks. Outputs are "
        "meant for execution on real servers and pipelines, not high-level narratives."
    ),
    llm=llm
)

maintenance_agent = Agent(
    role="SRE / Maintenance Owner",
    goal=(
        "Define post-release operations: monitoring, patching, incidents, capacity, and continuous "
        "improvement with concrete runbooks and schedules"
    ),
    backstory=(
        "Owns the system after go-live: SLIs/SLOs, on-call playbooks, dependency updates, backups, "
        "and technical debt triage. Writes maintenance plans teams can follow without re-prompting an LLM."
    ),
    llm=llm
)

