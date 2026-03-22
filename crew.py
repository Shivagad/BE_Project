# from crewai import Crew, Task
# from agents import requirement_agent, design_agent, coding_agent, testing_agent, deployment_agent

# def run_requirement(project):
#     task = Task(
#         description=f"Create Software Requirement Specification (SRS) for {project}",
#         expected_output="Detailed SRS document including actors, modules, and system features,and all Functional and Non Functional Requirement",
#         agent=requirement_agent
#     )
#     return requirement_agent.execute_task(task)

# def run_design(requirement_output):
#     task = Task(
#         description=(
#             "Create a System Design document based on the following SRS.\n\n"
#             "REQUIREMENTS:\n"
#             "- Include multiple Mermaid diagrams using fenced blocks exactly like:\n"
#             "  ```mermaid\n"
#             "  <diagram>\n"
#             "  ```\n"
#             "- At minimum include: high-level architecture diagram, ER diagram (erDiagram), "
#             "sequence diagram, and a component diagram.\n\n"
#             f"SRS:\n{requirement_output}"
#         ),
#         expected_output=(
#             "System design document with clear sections and multiple Mermaid diagrams "
#             "(architecture, ER, sequence, components, etc.)"
#         ),
#         agent=design_agent
#     )
#     return design_agent.execute_task(task)

# def run_coding(design_output,requirement_output):
#     task = Task(
#         description=(
#             "Generate a COMPLETE production-ready MERN Stack application based on the following system design.\n\n"

#             "STRICT REQUIREMENTS:\n"
#             "- The project MUST use the MERN Stack:\n"
#             "  * MongoDB (database)\n"
#             "  * Express.js (backend framework)\n"
#             "  * React.js (frontend)\n"
#             "  * Node.js (runtime)\n"
#             "- Do NOT use any other backend language.\n"
#             "- The project must be fully runnable locally.\n"
#             "- Follow best practices for modular and maintainable code.\n\n"

#             "OUTPUT FORMAT (VERY IMPORTANT):\n"
#             "- The output MUST be a multi-file project.\n"
#             "- Each file must be written in separate fenced blocks using EXACT format:\n"
#             "  ```file:relative/path/from/project/root\n"
#             "  <file contents>\n"
#             "  ```\n"
#             "- Every file must be in its own block.\n\n"

#             "PROJECT STRUCTURE REQUIREMENTS:\n"
#             "project-root/\n"
#             " ├── server/\n"
#             " │   ├── package.json\n"
#             " │   ├── .env.example\n"
#             " │   └── src/\n"
#             " │       ├── index.js\n"
#             " │       ├── config/db.js\n"
#             " │       ├── models/User.js\n"
#             " │       ├── routes/userRoutes.js\n"
#             " │       ├── controllers/userController.js\n"
#             " │       └── middleware/errorHandler.js\n"
#             " │\n"
#             " ├── client/\n"
#             " │   ├── package.json\n"
#             " │   ├── vite.config.js\n"
#             " │   └── src/\n"
#             " │       ├── main.jsx\n"
#             " │       ├── App.jsx\n"
#             " │       ├── pages/Home.jsx\n"
#             " │       ├── components/Navbar.jsx\n"
#             " │       └── services/api.js\n"
#             " │\n"
#             " └── README.md\n\n"
            
#             "you can add more files and folders if required  to fulfill the functional and nonfunctional requirement"

#             "BACKEND REQUIREMENTS:\n"
#             "- Express server setup\n"
#             "- MongoDB connection using mongoose\n"
#             "- Environment variables using dotenv\n"
#             "- REST API endpoints\n"
#             "- MVC architecture (Routes → Controllers → Models)\n"
#             "- CORS enabled\n"
#             "- Error handling middleware\n"
#             "- CRUD APIs for User resource\n\n"

#             "Example API routes:\n"
#             "GET /api/users\n"
#             "POST /api/users\n"
#             "PUT /api/users/:id\n"
#             "DELETE /api/users/:id\n\n"

#             "DATABASE REQUIREMENTS:\n"
#             "- Use MongoDB with mongoose\n"
#             "- Create a User model with fields:\n"
#             "  name\n"
#             "  email\n"
#             "  role\n"
#             "  createdAt\n\n"

#             "FRONTEND REQUIREMENTS:\n"
#             "- React application using Vite\n"
#             "- Functional components\n"
#             "- React Router for navigation\n"
#             "- Axios for API requests\n"
#             "- Pages for:\n"
#             "  * Home\n"
#             "  * User List\n"
#             "  * Add User Form\n"
#             "- Components like Navbar\n\n"

#             "API INTEGRATION:\n"
#             "- React frontend must call backend APIs using Axios\n"
#             "- Implement Create, Read, Update, Delete operations\n\n"

#             "README REQUIREMENTS:\n"
#             "- Project overview\n"
#             "- Installation steps\n"
#             "- Backend setup:\n"
#             "  cd server\n"
#             "  npm install\n"
#             "  npm run dev\n"
#             "- Frontend setup:\n"
#             "  cd client\n"
#             "  npm install\n"
#             "  npm run dev\n"
#             "- MongoDB setup instructions\n"
#             "- Environment variables example\n"
#             "- API documentation\n\n"

#             "IMPORTANT RULES:\n"
#             "- Ensure the generated code is complete and runnable.\n"
#             "- Include all required dependencies in package.json.\n"
#             "- Ensure imports are correct.\n\n"

#             f"SYSTEM DESIGN INPUT:\n{design_output}"
#             f"Requirement phase output:\n{requirement_output}"
#         ),
#         expected_output="A complete MERN stack codebase emitted as multiple ```file:...``` blocks",
#         agent=coding_agent
#     )

#     return coding_agent.execute_task(task)

# def run_testing(coding_output):
#     task = Task(
#         description=f"Create test cases for the code: {coding_output}",
#         expected_output="Test cases and test scripts",
#         agent=testing_agent
#     )
#     return testing_agent.execute_task(task)

# def run_deployment(testing_output):
#     task = Task(
#         description=f"Deploy the application based on testing: {testing_output}",
#         expected_output="Deployment scripts and instructions",
#         agent=deployment_agent
#     )
#     return deployment_agent.execute_task(task)

# def run_sdlc(project_idea):
#     # Old function, can keep or remove
#     pass


from crewai import Crew, Task
from agents import (
    requirement_agent,
    design_agent,
    coding_agent,
    testing_agent,
    deployment_agent,
    maintenance_agent,
)


# ─────────────────────────────────────────────────────────────────────────────
# TASK 1 ── SOFTWARE REQUIREMENTS SPECIFICATION
# ─────────────────────────────────────────────────────────────────────────────

def run_requirement(project):
    task = Task(
        description=(
            "You are a Senior Business Analyst and Requirements Engineer with 15+ years of "
            "experience writing IEEE-830 compliant Software Requirement Specifications.\n\n"

            f"PROJECT: {project}\n\n"

            "════════════════════════════════════════════════════════════\n"
            "YOUR MISSION\n"
            "════════════════════════════════════════════════════════════\n"
            "Produce a COMPLETE, EXHAUSTIVE SRS document. Do NOT omit any section. "
            "Every section must be fully elaborated — no placeholders, no 'TBD', no 'etc.'.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "DOCUMENT STRUCTURE (follow exactly)\n"
            "════════════════════════════════════════════════════════════\n\n"

            "## 1. Introduction\n"
            "   1.1 Purpose of the document\n"
            "   1.2 Scope — what the system will and will NOT do\n"
            "   1.3 Definitions, acronyms, abbreviations\n"
            "   1.4 References and standards used\n"
            "   1.5 Overview of the rest of the document\n\n"

            "## 2. Overall Description\n"
            "   2.1 Product perspective — standalone vs. part of a larger system\n"
            "   2.2 Product functions — high-level feature list (min 10)\n"
            "   2.3 User characteristics — skill level, domain knowledge, accessibility needs\n"
            "   2.4 Constraints — hardware, OS, regulatory, budget, timeline\n"
            "   2.5 Assumptions and dependencies\n"
            "   2.6 Apportioning of requirements — phased release plan\n\n"

            "## 3. Actors & Roles\n"
            "   - List every actor (human, external system, time-based trigger)\n"
            "   - For each: name, description, goals, permissions, interaction frequency\n\n"

            "## 4. Use Cases\n"
            "   - Minimum 10 detailed use cases\n"
            "   - Each use case must include:\n"
            "     * UC-ID, Name, Description\n"
            "     * Primary Actor, Secondary Actors\n"
            "     * Preconditions\n"
            "     * Main Success Scenario (numbered steps)\n"
            "     * Alternative Flows (at least 2 per UC)\n"
            "     * Exception / Error Flows (at least 2 per UC)\n"
            "     * Postconditions\n"
            "     * Business Rules triggered\n\n"

            "## 5. Functional Requirements\n"
            "   - Format: FR-XXX | Module | Description | Priority (Must/Should/Nice)\n"
            "   - Cover: Authentication, Authorization, CRUD for every entity, "
            "     Search/Filter/Sort/Pagination, Notifications, Reporting, Audit Logging, "
            "     File Upload/Download, Data Export, Role Management, Settings/Config\n"
            "   - Minimum 40 functional requirements\n\n"

            "## 6. Non-Functional Requirements\n"
            "   6.1 Performance — response time targets, throughput, load (e.g., 1000 RPS)\n"
            "   6.2 Scalability — horizontal/vertical scaling strategy\n"
            "   6.3 Reliability & Availability — uptime SLA, MTTR, MTBF\n"
            "   6.4 Security — OWASP Top 10 mitigations, encryption at rest & in transit, "
            "       MFA, rate limiting, session management, CSP headers\n"
            "   6.5 Usability — WCAG 2.1 AA, responsive design breakpoints, i18n/l10n\n"
            "   6.6 Maintainability — code coverage threshold, documentation standards\n"
            "   6.7 Portability — supported browsers, OS, mobile platforms\n"
            "   6.8 Compliance — GDPR / CCPA / HIPAA (if applicable), data retention policy\n"
            "   6.9 Disaster Recovery — RPO and RTO targets, backup frequency\n"
            "   6.10 Observability — logging, metrics, alerting, distributed tracing\n\n"

            "## 7. Data Requirements\n"
            "   - All entities with full attribute lists, data types, constraints, and validation rules\n"
            "   - Data volume estimates and growth projections\n"
            "   - Data retention and archiving policies\n\n"

            "## 8. Interface Requirements\n"
            "   8.1 User Interfaces — screen list, navigation flow description\n"
            "   8.2 Hardware Interfaces\n"
            "   8.3 Software / API Interfaces (third-party integrations)\n"
            "   8.4 Communication Interfaces — protocols, message formats\n\n"

            "## 9. Business Rules\n"
            "   - BR-XXX | Rule description | Enforcement point\n"
            "   - Minimum 15 business rules\n\n"

            "## 10. Constraints & Risks\n"
            "   - Technical constraints (language, framework, cloud provider)\n"
            "   - Risk register: Risk | Likelihood | Impact | Mitigation\n\n"

            "## 11. Acceptance Criteria\n"
            "   - Per major feature, Gherkin-style (Given / When / Then)\n\n"

            "## 12. Glossary\n\n"

            "════════════════════════════════════════════════════════════\n"
            "QUALITY RULES\n"
            "════════════════════════════════════════════════════════════\n"
            "- Every requirement must be testable and unambiguous.\n"
            "- No vague language ('fast', 'user-friendly', 'good performance').\n"
            "- Use measurable criteria everywhere (e.g., 'page loads in < 2 s at P95').\n"
            "- Think adversarially: what can go wrong? Include those edge cases.\n"
            "- Think about concurrent users, partial failures, malformed inputs, "
            "  network timeouts, third-party service outages, and data corruption scenarios.\n"
        ),
        expected_output=(
            "A complete IEEE-830 compliant SRS document with all 12 sections fully elaborated, "
            "minimum 40 functional requirements, 10 non-functional requirement categories, "
            "10+ use cases with alternative/error flows, 15+ business rules, "
            "acceptance criteria in Gherkin format, and a full glossary. "
            "No section should be empty or contain placeholder text."
        ),
        agent=requirement_agent
    )
    return requirement_agent.execute_task(task)


# ─────────────────────────────────────────────────────────────────────────────
# TASK 2 ── SYSTEM DESIGN
# ─────────────────────────────────────────────────────────────────────────────

def run_design(requirement_output):
    task = Task(
        description=(
            "You are a Principal Software Architect with deep expertise in distributed systems, "
            "cloud-native design, and MERN stack applications.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "INPUT — SRS DOCUMENT\n"
            "════════════════════════════════════════════════════════════\n"
            f"{requirement_output}\n\n"

            "════════════════════════════════════════════════════════════\n"
            "YOUR MISSION\n"
            "════════════════════════════════════════════════════════════\n"
            "Produce a COMPLETE System Design Document. Every section must be fully elaborated.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "DOCUMENT STRUCTURE\n"
            "════════════════════════════════════════════════════════════\n\n"

            "## 1. Architecture Overview\n"
            "   - Chosen architectural pattern with justification (e.g., layered MVC + REST)\n"
            "   - Trade-off analysis vs. alternatives considered\n"
            "   - High-level component list\n\n"
            "   ```mermaid\n"
            "   graph TD\n"
            "     %% High-level architecture diagram\n"
            "   ```\n\n"

            "## 2. System Context Diagram\n"
            "   - System boundary, all external actors and systems\n"
            "   ```mermaid\n"
            "   graph LR\n"
            "     %% Context diagram\n"
            "   ```\n\n"

            "## 3. Component / Module Design\n"
            "   - Every module: responsibility, interfaces exposed, interfaces consumed\n"
            "   - Dependency rules (no circular dependencies)\n"
            "   ```mermaid\n"
            "   graph TD\n"
            "     %% Component diagram\n"
            "   ```\n\n"

            "## 4. Database Design\n"
            "   4.1 Entity-Relationship Diagram (complete, all entities from SRS)\n"
            "   ```mermaid\n"
            "   erDiagram\n"
            "     %% ER diagram\n"
            "   ```\n"
            "   4.2 Collection/Table schemas with full field definitions\n"
            "   4.3 Indexes — list every index with justification\n"
            "   4.4 Data access patterns and query strategies\n"
            "   4.5 Sharding / replication strategy\n\n"

            "## 5. API Design\n"
            "   - RESTful endpoint catalogue (method, path, request body, response, status codes)\n"
            "   - Authentication flow (JWT / OAuth2)\n"
            "   - Versioning strategy\n"
            "   - Rate limiting and throttling design\n"
            "   - Error response schema (RFC 7807 Problem Details)\n\n"

            "## 6. Sequence Diagrams (minimum 5)\n"
            "   - User Registration & Login\n"
            "   - Core CRUD happy path\n"
            "   - Error / failure path\n"
            "   - Third-party integration flow\n"
            "   - Background job / async processing flow\n"
            "   ```mermaid\n"
            "   sequenceDiagram\n"
            "     %% sequence diagram\n"
            "   ```\n\n"

            "## 7. State Machine Diagrams (for stateful entities)\n"
            "   ```mermaid\n"
            "   stateDiagram-v2\n"
            "     %% state diagram\n"
            "   ```\n\n"

            "## 8. Security Design\n"
            "   - AuthN/AuthZ architecture\n"
            "   - Token lifecycle (issuance, refresh, revocation)\n"
            "   - OWASP Top 10 countermeasures mapped to components\n"
            "   - Input validation and sanitisation strategy\n"
            "   - Secrets management approach\n\n"

            "## 9. Frontend Architecture\n"
            "   - Folder structure and naming conventions\n"
            "   - State management strategy (Context API / Redux / Zustand)\n"
            "   - Routing design (public vs. protected routes)\n"
            "   - Component hierarchy diagram\n"
            "   - API service layer design\n"
            "   - Error boundary and loading state patterns\n\n"

            "## 10. Infrastructure & Deployment Design\n"
            "   - Target environment (local dev, staging, production)\n"
            "   - Docker Compose setup for local development\n"
            "   - CI/CD pipeline stages\n"
            "   - Environment variable management\n\n"

            "## 11. Observability Design\n"
            "   - Logging strategy (structured JSON logs, log levels)\n"
            "   - Health check endpoints (/health, /ready)\n"
            "   - Key metrics to collect\n\n"

            "## 12. Non-Functional Requirement Mapping\n"
            "   - Table: NFR → Design decision that satisfies it\n\n"

            "## 13. Design Decisions Log\n"
            "   - ADR (Architecture Decision Record) for each major decision\n"
            "   - Format: Context | Decision | Rationale | Consequences\n\n"

            "════════════════════════════════════════════════════════════\n"
            "MERMAID RULES\n"
            "════════════════════════════════════════════════════════════\n"
            "- Use fenced code blocks: ```mermaid ... ```\n"
            "- All diagrams must be syntactically valid Mermaid.\n"
            "- Use meaningful node names, not generic A/B/C labels.\n"
            "- Minimum diagrams: 1 architecture, 1 context, 1 component, "
            "  1 erDiagram, 5 sequence, 1 stateDiagram = 10 total.\n"
        ),
        expected_output=(
            "A complete System Design Document with 13 sections, minimum 10 valid Mermaid diagrams "
            "(architecture, context, component, ER, 5 sequence, state), full API catalogue, "
            "security design, frontend architecture, infrastructure plan, and ADR log. "
            "No section should be empty or contain placeholder text."
        ),
        agent=design_agent
    )
    return design_agent.execute_task(task)


# ─────────────────────────────────────────────────────────────────────────────
# TASK 3 ── CODE GENERATION
# ─────────────────────────────────────────────────────────────────────────────

def run_coding(design_output, requirement_output):
    task = Task(
        description=(
            "You are a Senior Full-Stack Engineer specialising in production-grade MERN applications. "
            "Your code is clean, modular, secure, and fully runnable out of the box.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "INPUTS\n"
            "════════════════════════════════════════════════════════════\n"
            f"SYSTEM DESIGN:\n{design_output}\n\n"
            f"SRS:\n{requirement_output}\n\n"

            "════════════════════════════════════════════════════════════\n"
            "TECHNOLOGY STACK (non-negotiable)\n"
            "════════════════════════════════════════════════════════════\n"
            "Backend  : Node.js + Express.js\n"
            "Database : MongoDB + Mongoose\n"
            "Frontend : React 18 + Vite\n"
            "HTTP     : Axios\n"
            "Auth     : JWT (jsonwebtoken + bcryptjs)\n"
            "Validation: express-validator or Joi\n"
            "Env      : dotenv\n"
            "CORS     : cors package\n\n"

            "════════════════════════════════════════════════════════════\n"
            "OUTPUT FORMAT (CRITICAL — follow exactly)\n"
            "════════════════════════════════════════════════════════════\n"
            "Every file in its own fenced block:\n"
            "```file:relative/path/from/project/root\n"
            "<complete file contents — no truncation, no '...'>\n"
            "```\n"
            "Do NOT output explanatory prose between file blocks.\n"
            "Do NOT use triple backticks inside a file block.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "MANDATORY PROJECT STRUCTURE\n"
            "════════════════════════════════════════════════════════════\n"
            "project-root/\n"
            "├── server/\n"
            "│   ├── package.json            ← all deps including dev\n"
            "│   ├── .env.example\n"
            "│   ├── .eslintrc.js\n"
            "│   └── src/\n"
            "│       ├── index.js            ← server entry, graceful shutdown\n"
            "│       ├── app.js              ← Express app (separate from server)\n"
            "│       ├── config/\n"
            "│       │   ├── db.js           ← Mongoose connection with retry\n"
            "│       │   └── config.js       ← centralised env vars\n"
            "│       ├── models/             ← Mongoose models for ALL entities\n"
            "│       ├── routes/             ← route files for ALL resources\n"
            "│       ├── controllers/        ← controllers for ALL resources\n"
            "│       ├── middleware/\n"
            "│       │   ├── auth.js         ← JWT verify middleware\n"
            "│       │   ├── validate.js     ← validation middleware\n"
            "│       │   ├── errorHandler.js ← global error handler (RFC 7807)\n"
            "│       │   ├── rateLimiter.js  ← express-rate-limit setup\n"
            "│       │   └── logger.js       ← morgan / winston logger\n"
            "│       ├── utils/\n"
            "│       │   ├── ApiError.js     ← custom error class\n"
            "│       │   └── asyncHandler.js ← try/catch wrapper\n"
            "│       └── validators/         ← Joi or express-validator schemas\n"
            "│\n"
            "├── client/\n"
            "│   ├── package.json\n"
            "│   ├── vite.config.js          ← proxy to backend\n"
            "│   ├── index.html\n"
            "│   └── src/\n"
            "│       ├── main.jsx\n"
            "│       ├── App.jsx             ← Router setup, protected routes\n"
            "│       ├── contexts/           ← AuthContext, etc.\n"
            "│       ├── hooks/              ← custom hooks (useAuth, useFetch…)\n"
            "│       ├── pages/              ← one file per page\n"
            "│       ├── components/         ← reusable UI components\n"
            "│       ├── services/\n"
            "│       │   └── api.js          ← Axios instance + interceptors\n"
            "│       └── utils/\n"
            "│           └── helpers.js\n"
            "│\n"
            "├── docker-compose.yml\n"
            "└── README.md\n\n"

            "════════════════════════════════════════════════════════════\n"
            "BACKEND IMPLEMENTATION REQUIREMENTS\n"
            "════════════════════════════════════════════════════════════\n"
            "1. MODELS\n"
            "   - Mongoose schema for EVERY entity defined in the SRS\n"
            "   - Timestamps (createdAt, updatedAt) on all models\n"
            "   - Input validation at schema level (required, minlength, maxlength, enum, match)\n"
            "   - Pre-save hooks where needed (e.g., password hashing)\n"
            "   - Instance methods and statics where appropriate\n"
            "   - Indexes declared in schema\n\n"
            "2. ROUTES & CONTROLLERS\n"
            "   - CRUD + search/filter/pagination for ALL resources\n"
            "   - Route-level auth middleware (protect, restrictTo)\n"
            "   - Request validation middleware applied to mutating routes\n"
            "   - All controller functions wrapped in asyncHandler\n"
            "   - Consistent response envelope: { success, data, message, pagination? }\n\n"
            "3. AUTH SYSTEM\n"
            "   - POST /api/auth/register (hash password, return JWT)\n"
            "   - POST /api/auth/login (compare hash, return JWT + refresh token)\n"
            "   - POST /api/auth/refresh (issue new access token)\n"
            "   - POST /api/auth/logout (blacklist / clear refresh token)\n"
            "   - GET  /api/auth/me (current user)\n"
            "   - Role-based access control (admin, user, etc.)\n\n"
            "4. ERROR HANDLING\n"
            "   - Custom ApiError class with statusCode, isOperational\n"
            "   - Global error handler differentiating operational vs. programmer errors\n"
            "   - Handle: ValidationError, CastError, duplicate key (11000), JWT errors, "
            "     404 not found, 429 rate limit, 500 unexpected\n"
            "   - Never leak stack traces in production\n\n"
            "5. SECURITY\n"
            "   - helmet for HTTP headers\n"
            "   - express-rate-limit on auth and sensitive routes\n"
            "   - mongo-sanitize against NoSQL injection\n"
            "   - xss-clean or equivalent\n"
            "   - CORS configured with allowed origins from env\n"
            "   - Passwords never returned in API responses (select: false)\n\n"
            "6. LOGGING\n"
            "   - Morgan HTTP request logging\n"
            "   - Winston structured JSON logger\n"
            "   - Different log levels for dev vs. production\n\n"
            "7. GRACEFUL SHUTDOWN\n"
            "   - Listen for SIGTERM / SIGINT\n"
            "   - Close DB connection and HTTP server cleanly\n\n"
            "8. HEALTH CHECK\n"
            "   - GET /health → { status: 'ok', uptime, timestamp }\n\n"

            "════════════════════════════════════════════════════════════\n"
            "FRONTEND IMPLEMENTATION REQUIREMENTS\n"
            "════════════════════════════════════════════════════════════\n"
            "1. ROUTING (React Router v6)\n"
            "   - Public routes: Login, Register, NotFound\n"
            "   - Protected routes: all authenticated pages (use PrivateRoute component)\n"
            "   - 404 fallback\n\n"
            "2. AUTH FLOW\n"
            "   - AuthContext with login, logout, register, user state\n"
            "   - JWT stored in httpOnly cookie OR memory (not localStorage)\n"
            "   - Axios interceptors: attach token, handle 401 refresh flow\n"
            "   - Auto-redirect to login when token expires\n\n"
            "3. PAGES (minimum)\n"
            "   - LoginPage, RegisterPage\n"
            "   - Dashboard / HomePage\n"
            "   - List page with search, filter, pagination for each main entity\n"
            "   - Detail / View page\n"
            "   - Create / Edit form page with validation\n"
            "   - 404 NotFoundPage\n\n"
            "4. COMPONENTS\n"
            "   - Navbar (with auth state awareness)\n"
            "   - Sidebar (if applicable)\n"
            "   - DataTable with sort, filter, pagination\n"
            "   - Modal / Dialog\n"
            "   - Form components (Input, Select, Button) with error states\n"
            "   - LoadingSpinner\n"
            "   - ErrorBoundary\n"
            "   - Toast / Notification system\n\n"
            "5. API LAYER\n"
            "   - Axios instance with baseURL, timeout, headers\n"
            "   - Request interceptor: attach Authorization header\n"
            "   - Response interceptor: handle 401, refresh token, global error toast\n"
            "   - Separate service files per resource (authService, userService, etc.)\n\n"
            "6. STATE MANAGEMENT\n"
            "   - React Context for auth and global UI state\n"
            "   - Local component state for form and UI-only state\n"
            "   - Loading and error states handled in every async operation\n\n"
            "7. FORM HANDLING\n"
            "   - Client-side validation (required, email format, min/max length, password strength)\n"
            "   - Inline error messages per field\n"
            "   - Disable submit button while loading\n"
            "   - Success feedback after submit\n\n"

            "════════════════════════════════════════════════════════════\n"
            "DOCKER COMPOSE\n"
            "════════════════════════════════════════════════════════════\n"
            "- Services: mongodb, server, client\n"
            "- Named volumes for MongoDB data\n"
            "- Environment variables from .env files\n"
            "- Health checks on all services\n"
            "- Correct depends_on ordering\n\n"

            "════════════════════════════════════════════════════════════\n"
            "README REQUIREMENTS\n"
            "════════════════════════════════════════════════════════════\n"
            "- Project overview and feature list\n"
            "- Prerequisites (Node version, MongoDB)\n"
            "- Quick start with Docker Compose\n"
            "- Manual setup (server + client separately)\n"
            "- Environment variables table (.env.example explained)\n"
            "- Complete API documentation (method, URL, auth?, body, response)\n"
            "- Folder structure explanation\n"
            "- Contributing guide\n\n"

            "════════════════════════════════════════════════════════════\n"
            "ABSOLUTE RULES\n"
            "════════════════════════════════════════════════════════════\n"
            "- Every file must be COMPLETE. No '...', no 'add more here', no truncation.\n"
            "- All imports must resolve (no missing modules).\n"
            "- package.json files must include ALL used packages with compatible versions.\n"
            "- Code must be runnable with: npm install && npm run dev (both server and client).\n"
            "- Follow ESLint best practices; no console.log in production paths.\n"
            "- No hardcoded secrets; all sensitive values via environment variables.\n"
        ),
        expected_output=(
            "A complete, runnable MERN stack application emitted as ```file:...``` blocks. "
            "Includes: all Mongoose models, full CRUD + auth controllers/routes, security middleware, "
            "global error handler, Winston logger, React pages (login, register, dashboard, list, detail, form, 404), "
            "AuthContext, Axios interceptors, DataTable with pagination, ErrorBoundary, "
            "Toast system, Docker Compose, and a comprehensive README. "
            "Every file is complete — no truncation, no placeholders."
        ),
        agent=coding_agent
    )
    return coding_agent.execute_task(task)


# ─────────────────────────────────────────────────────────────────────────────
# TASK 4 ── TESTING
# ─────────────────────────────────────────────────────────────────────────────

def run_testing(coding_output, requirement_output):
    task = Task(
        description=(
            "You are a Senior QA Engineer and Test Architect with expertise in unit, integration, "
            "E2E, performance, and security testing for MERN stack applications.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "INPUTS\n"
            "════════════════════════════════════════════════════════════\n"
            f"CODEBASE:\n{coding_output}\n\n"
            f"SRS (for acceptance criteria):\n{requirement_output}\n\n"

            "════════════════════════════════════════════════════════════\n"
            "OUTPUT FORMAT\n"
            "════════════════════════════════════════════════════════════\n"
            "Use the same ```file:path``` format as the codebase.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "TESTING DELIVERABLES\n"
            "════════════════════════════════════════════════════════════\n\n"

            "## A. Test Strategy Document (docs/TEST_STRATEGY.md)\n"
            "   - Testing levels: unit, integration, E2E, performance, security\n"
            "   - Tools chosen and rationale\n"
            "   - Coverage targets (unit ≥ 80%, integration ≥ 70%)\n"
            "   - Test data management approach\n"
            "   - CI integration plan\n\n"

            "## B. Backend Unit Tests (server/src/**/__tests__/)\n"
            "   Framework: Jest + Supertest\n"
            "   Required test suites:\n"
            "   1. Model tests — schema validation, virtuals, methods\n"
            "      - Valid data creates document successfully\n"
            "      - Required fields throw ValidationError\n"
            "      - Unique constraint prevents duplicates\n"
            "      - Invalid enum values rejected\n"
            "      - Min/max length enforced\n"
            "      - Pre-save hooks execute correctly\n"
            "   2. Controller / Route integration tests (with mongodb-memory-server)\n"
            "      - GET list: returns 200 + array, handles empty collection\n"
            "      - GET list: pagination (page, limit, total)\n"
            "      - GET list: filter and sort parameters work\n"
            "      - GET by ID: 200 on valid ID, 404 on non-existent, 400 on invalid ObjectId\n"
            "      - POST create: 201 on valid body, 400 on missing required fields, "
            "        400 on invalid email, 409 on duplicate\n"
            "      - PUT update: 200 on valid, 404 on missing, 400 on validation fail\n"
            "      - DELETE: 200 on valid, 404 on missing\n"
            "      - Auth routes: register, login, logout, refresh, /me\n"
            "      - Protected routes: 401 without token, 403 insufficient role\n"
            "   3. Middleware tests\n"
            "      - errorHandler formats errors correctly\n"
            "      - auth middleware accepts valid JWT, rejects expired/malformed\n"
            "      - rateLimiter blocks after threshold\n"
            "      - validate middleware rejects bad payloads\n"
            "   4. Utility tests\n"
            "      - ApiError carries correct statusCode and isOperational flag\n"
            "      - asyncHandler catches errors and passes to next\n\n"

            "## C. Frontend Unit Tests (client/src/**/__tests__/)\n"
            "   Framework: Vitest + React Testing Library\n"
            "   Required test suites:\n"
            "   1. Component tests\n"
            "      - Navbar renders correct links for authenticated vs. unauthenticated user\n"
            "      - LoginPage: renders form, shows validation errors, calls API on submit\n"
            "      - RegisterPage: password mismatch shows error\n"
            "      - DataTable: renders rows, pagination controls, empty state\n"
            "      - Modal: opens and closes correctly\n"
            "      - ErrorBoundary: catches render errors and shows fallback\n"
            "      - LoadingSpinner: renders when loading prop is true\n"
            "   2. Hook tests\n"
            "      - useAuth: login sets user, logout clears user\n"
            "      - useFetch: loading/error/data states\n"
            "   3. Context tests\n"
            "      - AuthContext provides correct initial state\n"
            "      - AuthContext updates on login and logout\n"
            "   4. Service/API tests (mocked Axios)\n"
            "      - authService.login sends correct payload, returns token\n"
            "      - Interceptor attaches Authorization header\n"
            "      - Interceptor handles 401 and triggers refresh\n\n"

            "## D. Edge Case Test Matrix (docs/EDGE_CASES.md)\n"
            "   Enumerate and write tests for:\n"
            "   - Empty string inputs\n"
            "   - Extremely long strings (> max length)\n"
            "   - SQL/NoSQL injection strings\n"
            "   - XSS payloads in text fields\n"
            "   - Invalid ObjectId formats\n"
            "   - Concurrent duplicate POST requests (race condition)\n"
            "   - Expired JWT token\n"
            "   - Tampered JWT signature\n"
            "   - JWT with wrong algorithm\n"
            "   - Missing Authorization header\n"
            "   - Malformed JSON body\n"
            "   - Extremely large payload (> 10 MB)\n"
            "   - Negative page/limit pagination values\n"
            "   - page=0, limit=0, limit=99999\n"
            "   - Non-numeric values for numeric fields\n"
            "   - Date fields with invalid formats\n"
            "   - Enum fields with unlisted values\n"
            "   - Partial update (PATCH) with no fields\n"
            "   - Accessing another user's resource (authorization bypass attempt)\n"
            "   - Simultaneous login from multiple devices\n"
            "   - Request with extra/unexpected fields (should be stripped)\n\n"

            "## E. Performance Tests (tests/performance/)\n"
            "   Tool: k6 or Artillery config file\n"
            "   Scenarios:\n"
            "   - Baseline: 10 VUs, 1 min — all key endpoints\n"
            "   - Ramp-up: 0→100 VUs over 5 min\n"
            "   - Spike: 0→500 VUs in 10 s, hold 30 s, drop to 0\n"
            "   - Soak: 50 VUs for 30 min\n"
            "   Pass criteria: P95 < 500 ms, error rate < 1%\n\n"

            "## F. Security Tests (docs/SECURITY_TEST_PLAN.md)\n"
            "   - OWASP Top 10 test checklist\n"
            "   - Rate limiting verification steps\n"
            "   - Authentication bypass attempts\n"
            "   - IDOR (Insecure Direct Object Reference) test cases\n"
            "   - Mass assignment test cases\n"
            "   - CORS misconfiguration checks\n\n"

            "## G. Test Configuration Files\n"
            "   - server/jest.config.js\n"
            "   - server/jest.setup.js (mongodb-memory-server setup/teardown)\n"
            "   - client/vitest.config.js\n"
            "   - client/src/setupTests.js\n\n"

            "## H. CI Test Pipeline (.github/workflows/test.yml)\n"
            "   - Trigger on push and PR to main\n"
            "   - Jobs: lint, unit-test, integration-test, build\n"
            "   - Coverage report upload\n\n"

            "════════════════════════════════════════════════════════════\n"
            "QUALITY RULES\n"
            "════════════════════════════════════════════════════════════\n"
            "- Every test must have a clear description of what it verifies.\n"
            "- Tests must be deterministic (no random failures).\n"
            "- Use beforeAll/afterAll for DB setup/teardown.\n"
            "- Mock external services (email, payment, etc.).\n"
            "- No hardcoded ports or credentials in tests.\n"
            "- Test files must be complete and runnable.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "OUTPUT STYLE (NOT GENERIC CHAT)\n"
            "════════════════════════════════════════════════════════════\n"
            "- Start with a short '## Execution summary' (bullets only): what you produced and how to run it.\n"
            "- Map tests to SRS sections or requirement IDs in a table (Requirement ID | Test file | What it proves).\n"
            "- Prefer ```file:...``` blocks and tables over long explanatory paragraphs.\n"
            "- Include a '## Local verification' section with exact npm/jest/vitest commands to run.\n"
        ),
        expected_output=(
            "Complete testing suite as ```file:...``` blocks including: Jest backend tests covering "
            "models, routes, controllers, middleware, and edge cases; Vitest frontend tests covering "
            "components, hooks, contexts, and services; edge case matrix document; k6 performance script; "
            "security test plan; Jest and Vitest config files; and GitHub Actions CI workflow. "
            "All test files are complete and immediately runnable."
        ),
        agent=testing_agent
    )
    return testing_agent.execute_task(task)


# ─────────────────────────────────────────────────────────────────────────────
# TASK 5 ── DEPLOYMENT
# ─────────────────────────────────────────────────────────────────────────────

def run_deployment(testing_output, coding_output):
    task = Task(
        description=(
            "You are a Senior DevOps Engineer and Site Reliability Engineer with deep expertise in "
            "containerisation, CI/CD, cloud infrastructure, and production operations.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "INPUTS\n"
            "════════════════════════════════════════════════════════════\n"
            f"TEST RESULTS / PIPELINE OUTPUT:\n{testing_output}\n\n"
            f"CODEBASE OVERVIEW (truncated if long):\n{(coding_output[:8000] + '…') if len(coding_output) > 8000 else coding_output}\n\n"

            "════════════════════════════════════════════════════════════\n"
            "OUTPUT FORMAT\n"
            "════════════════════════════════════════════════════════════\n"
            "Use the same ```file:path``` format. Also write a DEPLOYMENT_GUIDE.md.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "DELIVERABLES\n"
            "════════════════════════════════════════════════════════════\n\n"

            "## A. Docker Configuration\n"
            "   1. server/Dockerfile\n"
            "      - Multi-stage build (builder → production)\n"
            "      - Non-root user\n"
            "      - NODE_ENV=production\n"
            "      - Health check instruction\n"
            "      - .dockerignore\n"
            "   2. client/Dockerfile\n"
            "      - Multi-stage: build (Node) → serve (nginx:alpine)\n"
            "      - nginx.conf with gzip, cache headers, React Router fallback\n"
            "      - .dockerignore\n"
            "   3. docker-compose.yml (development)\n"
            "      - Services: mongodb, server, client\n"
            "      - Hot-reload volumes for dev\n"
            "      - Health checks and depends_on conditions\n"
            "      - Named volume for MongoDB data\n"
            "   4. docker-compose.prod.yml (production override)\n"
            "      - No source volume mounts\n"
            "      - Restart policies\n"
            "      - Resource limits\n\n"

            "## B. CI/CD Pipeline (.github/workflows/)\n"
            "   1. ci.yml — triggered on every push/PR\n"
            "      - Lint (ESLint)\n"
            "      - Unit tests (Jest + Vitest)\n"
            "      - Integration tests\n"
            "      - Build Docker images\n"
            "      - Upload coverage to Codecov\n"
            "   2. cd.yml — triggered on push to main / tag\n"
            "      - Build and push Docker images to registry (GHCR or Docker Hub)\n"
            "      - Tag images with git SHA and 'latest'\n"
            "      - Deploy to staging (SSH / kubectl)\n"
            "      - Smoke test staging\n"
            "      - Manual approval gate for production\n"
            "      - Deploy to production\n"
            "      - Post-deployment health check\n"
            "      - Rollback step on failure\n\n"

            "## C. Environment Configuration\n"
            "   - .env.example (server) — all variables documented\n"
            "   - .env.example (client) — all variables documented\n"
            "   - Environment variable validation at startup (fail fast if required vars missing)\n\n"

            "## D. Infrastructure as Code (optional but preferred)\n"
            "   - docker-compose based for simplicity\n"
            "   - Or Terraform snippets for cloud VPS/ECS if applicable\n\n"

            "## E. Monitoring & Alerting Setup\n"
            "   - docker-compose.monitoring.yml\n"
            "     * Prometheus (scrape Node.js app metrics)\n"
            "     * Grafana (with pre-built dashboard)\n"
            "     * Alertmanager rules (high error rate, high latency, pod restarts)\n"
            "   - prom-client integration in Express app\n"
            "   - Key metrics: HTTP request rate, error rate, P95 latency, DB connection pool\n\n"

            "## F. Backup & Disaster Recovery\n"
            "   - scripts/backup-mongo.sh — mongodump to S3 / local volume\n"
            "   - scripts/restore-mongo.sh — mongorestore from backup\n"
            "   - Backup cron schedule recommendation\n"
            "   - RTO/RPO targets and how they are met\n\n"

            "## G. Security Hardening Checklist (docs/SECURITY_HARDENING.md)\n"
            "   - Docker security: non-root user, read-only filesystem, no privileged\n"
            "   - Secrets management: never in image, use Docker secrets or env injection\n"
            "   - Network: internal Docker network, only necessary ports exposed\n"
            "   - TLS: nginx SSL termination setup instructions\n"
            "   - Dependency scanning: npm audit, Snyk\n"
            "   - Image vulnerability scanning: Trivy in CI\n\n"

            "## H. Deployment Guide (DEPLOYMENT_GUIDE.md)\n"
            "   - Prerequisites checklist\n"
            "   - Local development setup (step by step)\n"
            "   - Production deployment on VPS (step by step)\n"
            "   - Environment variables reference table\n"
            "   - Rollback procedure\n"
            "   - Health check URLs\n"
            "   - Troubleshooting FAQ (top 10 issues + solutions)\n"
            "   - Maintenance: log rotation, DB indexes, updates\n\n"

            "## I. Runbooks (docs/runbooks/)\n"
            "   - runbook-deploy.md\n"
            "   - runbook-rollback.md\n"
            "   - runbook-db-restore.md\n"
            "   - runbook-incident-response.md\n\n"

            "════════════════════════════════════════════════════════════\n"
            "QUALITY RULES\n"
            "════════════════════════════════════════════════════════════\n"
            "- All shell scripts must be executable and include #!/bin/bash + set -euo pipefail.\n"
            "- All YAML files must be syntactically valid.\n"
            "- Docker images must be minimal and secure.\n"
            "- CI/CD pipeline must handle failures gracefully with clear error messages.\n"
            "- No secrets or credentials hardcoded anywhere.\n"
            "- Every step in runbooks must be actionable (exact commands, not vague descriptions).\n\n"

            "════════════════════════════════════════════════════════════\n"
            "OUTPUT STYLE (NOT GENERIC CHAT)\n"
            "════════════════════════════════════════════════════════════\n"
            "- Start with '## Release readiness' table: Item | Status | Owner | Evidence (command or URL).\n"
            "- Minimize prose; deliver files (Dockerfile, compose, workflows, scripts) as ```file:...``` blocks.\n"
            "- End with '## Smoke test after deploy' — ordered list of curl/HTTP checks with expected status codes.\n"
        ),
        expected_output=(
            "Complete DevOps package as ```file:...``` blocks including: multi-stage Dockerfiles for "
            "server and client, nginx.conf, docker-compose (dev + prod + monitoring), GitHub Actions "
            "CI and CD workflows, Prometheus/Grafana monitoring setup, MongoDB backup/restore scripts, "
            "security hardening checklist, comprehensive DEPLOYMENT_GUIDE.md, and runbooks. "
            "All files are complete, syntactically valid, and immediately usable."
        ),
        agent=deployment_agent
    )
    return deployment_agent.execute_task(task)


# ─────────────────────────────────────────────────────────────────────────────
# TASK 6 ── MAINTENANCE (post-deployment)
# ─────────────────────────────────────────────────────────────────────────────

def run_maintenance(deployment_output, testing_output, requirement_output):
    task = Task(
        description=(
            "You are the owning SRE / Maintenance lead for this application after it has been deployed.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "INPUTS\n"
            "════════════════════════════════════════════════════════════\n"
            f"DEPLOYMENT / OPS PACKAGE:\n{deployment_output}\n\n"
            f"TESTING / QUALITY SIGNALS:\n{testing_output}\n\n"
            f"SRS (for SLAs, compliance, and feature lifecycle):\n{requirement_output}\n\n"

            "════════════════════════════════════════════════════════════\n"
            "OUTPUT FORMAT\n"
            "════════════════════════════════════════════════════════════\n"
            "Use ```file:relative/path``` blocks for every artifact. Also include markdown docs under docs/.\n\n"

            "════════════════════════════════════════════════════════════\n"
            "DELIVERABLES (concrete, operational)\n"
            "════════════════════════════════════════════════════════════\n\n"

            "## A. Maintenance plan (docs/MAINTENANCE_PLAN.md)\n"
            "   - Service ownership (roles: primary on-call, backup)\n"
            "   - SLIs/SLOs (availability, latency, error budget) tied to business features from the SRS\n"
            "   - Weekly / monthly / quarterly operational cadence (reviews, dependency audits, DR drills)\n"
            "   - Definition of Done for closing incidents and post-incident reviews\n\n"

            "## B. Routine operations runbook (docs/runbooks/runbook-routine-ops.md)\n"
            "   - Log rotation and disk space checks\n"
            "   - Database index health and slow query review\n"
            "   - Certificate renewal checks\n"
            "   - Scaling triggers (CPU, memory, queue depth) with exact kubectl/docker commands if applicable\n\n"

            "## C. Patching & dependency management\n"
            "   - docs/PATCHING_POLICY.md — semver strategy, npm audit cadence, OS image updates\n"
            "   - Optional: renovate.json or dependabot-style notes if not a full file\n\n"

            "## D. Incident management (docs/runbooks/runbook-incident-maintenance.md)\n"
            "   - Severity definitions (SEV1–SEV4) with response times\n"
            "   - Communication template (status page / stakeholders)\n"
            "   - Links between alerts (from deployment monitoring) and investigation steps\n\n"

            "## E. Change & release management (docs/CHANGE_MANAGEMENT.md)\n"
            "   - How hotfixes flow through CI/CD after initial deployment\n"
            "   - Feature flag retirement and cleanup checklist\n"
            "   - Data migration / backward compatibility rules for schema changes\n\n"

            "## F. Optional automation scripts (as files)\n"
            "   - scripts/health-check.sh — curls health endpoints, exits non-zero on failure\n"
            "   - scripts/report-versions.sh — prints node, npm, and key package versions for support tickets\n\n"

            "════════════════════════════════════════════════════════════\n"
            "OUTPUT STYLE (NOT GENERIC CHAT)\n"
            "════════════════════════════════════════════════════════════\n"
            "- Start with '## Handover summary' (max 8 bullets): what ops must do week-one vs ongoing.\n"
            "- Use tables for schedules (Task | Frequency | Tool | Owner).\n"
            "- No filler; every section must contain actionable steps or metrics.\n"
        ),
        expected_output=(
            "Maintenance package as ```file:...``` blocks: MAINTENANCE_PLAN.md, runbooks, patching policy, "
            "change management doc, and optional shell scripts. Content is operational, not conceptual."
        ),
        agent=maintenance_agent,
    )
    return maintenance_agent.execute_task(task)


# ─────────────────────────────────────────────────────────────────────────────
# ORCHESTRATOR
# ─────────────────────────────────────────────────────────────────────────────

def run_sdlc(project_idea, requirement_agent, design_agent, coding_agent, testing_agent, deployment_agent):
    """
    Full SDLC pipeline. Each phase feeds its output into the next.
    """
    print("\n" + "="*60)
    print("PHASE 1 — REQUIREMENTS")
    print("="*60)
    req_output = run_requirement(project_idea, requirement_agent)
    print(req_output)

    print("\n" + "="*60)
    print("PHASE 2 — SYSTEM DESIGN")
    print("="*60)
    design_output = run_design(req_output, design_agent)
    print(design_output)

    print("\n" + "="*60)
    print("PHASE 3 — CODE GENERATION")
    print("="*60)
    code_output = run_coding(design_output, req_output, coding_agent)
    print(code_output)

    print("\n" + "="*60)
    print("PHASE 4 — TESTING")
    print("="*60)
    test_output = run_testing(code_output, req_output, testing_agent)
    print(test_output)

    print("\n" + "="*60)
    print("PHASE 5 — DEPLOYMENT")
    print("="*60)
    deploy_output = run_deployment(test_output, code_output, deployment_agent)
    print(deploy_output)

    return {
        "requirements": req_output,
        "design": design_output,
        "code": code_output,
        "tests": test_output,
        "deployment": deploy_output,
    }