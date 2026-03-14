from crewai import Task
from agents import requirement_agent, design_agent, coding_agent, testing_agent, deployment_agent

def create_tasks(project_idea):

    requirement_task = Task(
        description=f"Create Software Requirement Specification (SRS) for {project_idea}",
        expected_output="Detailed SRS document including actors, modules, and system features",
        agent=requirement_agent
    )

    design_task = Task(
        description=f"Create system architecture and database design for {project_idea}. Include ER diagram in Mermaid format and architecture diagram in Mermaid format.",
        expected_output="Architecture explanation, database tables, ER diagram in ```mermaid ... ```, and system architecture diagram in ```mermaid ... ```",
        agent=design_agent
    )

    coding_task = Task(
        description=f"Generate complete, runnable MERN stack application for {project_idea}. Include MongoDB models, Express server in Node.js, React frontend. Output backend code in ```javascript server.js ```, frontend in ```jsx App.jsx ```, and database models in ```javascript models.js ```.",
        expected_output="Complete MERN code: backend server.js in ```javascript ... ```, frontend App.jsx in ```jsx ... ```, models.js in ```javascript ... ```",
        agent=coding_agent
    )

    testing_task = Task(
        description=f"Generate Jest test code for the generated MERN code in {project_idea}. Output the test code in ```javascript code ``` format and simulate running it.",
        expected_output="Test code in code blocks with simulated results",
        agent=testing_agent
    )

    deployment_task = Task(
        description=f"Provide deployment steps for {project_idea}",
        expected_output="Deployment steps using Docker or cloud",
        agent=deployment_agent
    )

    return [
        requirement_task,
        design_task,
        coding_task,
        testing_task,
        deployment_task
    ]