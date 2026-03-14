from crewai import Crew, Task
from agents import requirement_agent, design_agent, coding_agent, testing_agent, deployment_agent

def run_requirement(project):
    task = Task(
        description=f"Create Software Requirement Specification (SRS) for {project}",
        expected_output="Detailed SRS document including actors, modules, and system features,and all Functional and Non Functional Requirement",
        agent=requirement_agent
    )
    return requirement_agent.execute_task(task)

def run_design(requirement_output):
    task = Task(
        description=(
            "Create a System Design document based on the following SRS.\n\n"
            "REQUIREMENTS:\n"
            "- Include multiple Mermaid diagrams using fenced blocks exactly like:\n"
            "  ```mermaid\n"
            "  <diagram>\n"
            "  ```\n"
            "- At minimum include: high-level architecture diagram, ER diagram (erDiagram), "
            "sequence diagram, and a component diagram.\n\n"
            f"SRS:\n{requirement_output}"
        ),
        expected_output=(
            "System design document with clear sections and multiple Mermaid diagrams "
            "(architecture, ER, sequence, components, etc.)"
        ),
        agent=design_agent
    )
    return design_agent.execute_task(task)

def run_coding(design_output,requirement_output):
    task = Task(
        description=(
            "Generate a COMPLETE production-ready MERN Stack application based on the following system design.\n\n"

            "STRICT REQUIREMENTS:\n"
            "- The project MUST use the MERN Stack:\n"
            "  * MongoDB (database)\n"
            "  * Express.js (backend framework)\n"
            "  * React.js (frontend)\n"
            "  * Node.js (runtime)\n"
            "- Do NOT use any other backend language.\n"
            "- The project must be fully runnable locally.\n"
            "- Follow best practices for modular and maintainable code.\n\n"

            "OUTPUT FORMAT (VERY IMPORTANT):\n"
            "- The output MUST be a multi-file project.\n"
            "- Each file must be written in separate fenced blocks using EXACT format:\n"
            "  ```file:relative/path/from/project/root\n"
            "  <file contents>\n"
            "  ```\n"
            "- Every file must be in its own block.\n\n"

            "PROJECT STRUCTURE REQUIREMENTS:\n"
            "project-root/\n"
            " ├── server/\n"
            " │   ├── package.json\n"
            " │   ├── .env.example\n"
            " │   └── src/\n"
            " │       ├── index.js\n"
            " │       ├── config/db.js\n"
            " │       ├── models/User.js\n"
            " │       ├── routes/userRoutes.js\n"
            " │       ├── controllers/userController.js\n"
            " │       └── middleware/errorHandler.js\n"
            " │\n"
            " ├── client/\n"
            " │   ├── package.json\n"
            " │   ├── vite.config.js\n"
            " │   └── src/\n"
            " │       ├── main.jsx\n"
            " │       ├── App.jsx\n"
            " │       ├── pages/Home.jsx\n"
            " │       ├── components/Navbar.jsx\n"
            " │       └── services/api.js\n"
            " │\n"
            " └── README.md\n\n"
            
            "you can add more files and folders if required  to fulfill the functional and nonfunctional requirement"

            "BACKEND REQUIREMENTS:\n"
            "- Express server setup\n"
            "- MongoDB connection using mongoose\n"
            "- Environment variables using dotenv\n"
            "- REST API endpoints\n"
            "- MVC architecture (Routes → Controllers → Models)\n"
            "- CORS enabled\n"
            "- Error handling middleware\n"
            "- CRUD APIs for User resource\n\n"

            "Example API routes:\n"
            "GET /api/users\n"
            "POST /api/users\n"
            "PUT /api/users/:id\n"
            "DELETE /api/users/:id\n\n"

            "DATABASE REQUIREMENTS:\n"
            "- Use MongoDB with mongoose\n"
            "- Create a User model with fields:\n"
            "  name\n"
            "  email\n"
            "  role\n"
            "  createdAt\n\n"

            "FRONTEND REQUIREMENTS:\n"
            "- React application using Vite\n"
            "- Functional components\n"
            "- React Router for navigation\n"
            "- Axios for API requests\n"
            "- Pages for:\n"
            "  * Home\n"
            "  * User List\n"
            "  * Add User Form\n"
            "- Components like Navbar\n\n"

            "API INTEGRATION:\n"
            "- React frontend must call backend APIs using Axios\n"
            "- Implement Create, Read, Update, Delete operations\n\n"

            "README REQUIREMENTS:\n"
            "- Project overview\n"
            "- Installation steps\n"
            "- Backend setup:\n"
            "  cd server\n"
            "  npm install\n"
            "  npm run dev\n"
            "- Frontend setup:\n"
            "  cd client\n"
            "  npm install\n"
            "  npm run dev\n"
            "- MongoDB setup instructions\n"
            "- Environment variables example\n"
            "- API documentation\n\n"

            "IMPORTANT RULES:\n"
            "- Ensure the generated code is complete and runnable.\n"
            "- Include all required dependencies in package.json.\n"
            "- Ensure imports are correct.\n\n"

            f"SYSTEM DESIGN INPUT:\n{design_output}"
            f"Requirement phase output:\n{requirement_output}"
        ),
        expected_output="A complete MERN stack codebase emitted as multiple ```file:...``` blocks",
        agent=coding_agent
    )

    return coding_agent.execute_task(task)

def run_testing(coding_output):
    task = Task(
        description=f"Create test cases for the code: {coding_output}",
        expected_output="Test cases and test scripts",
        agent=testing_agent
    )
    return testing_agent.execute_task(task)

def run_deployment(testing_output):
    task = Task(
        description=f"Deploy the application based on testing: {testing_output}",
        expected_output="Deployment scripts and instructions",
        agent=deployment_agent
    )
    return deployment_agent.execute_task(task)

def run_sdlc(project_idea):
    # Old function, can keep or remove
    pass