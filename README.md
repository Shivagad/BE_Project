# Agentic AI SDLC Automation

An AI-powered Software Development Life Cycle (SDLC) automation tool that orchestrates the entire process from idea to deployable MERN stack application using specialized AI agents.

## Features

- **AI-Driven Phases**: Automated requirement analysis, system design, code generation, testing, and deployment guidance.
- **MERN Stack Generation**: Generates complete MongoDB, Express, React, Node.js applications.
- **In-Browser IDE**: Edit, create, and save files directly in the web interface with a VS Code-like experience.
- **Interactive Workflow**: Approve, modify, or iterate on each SDLC phase with AI assistance.
- **File Management**: Browse, edit, and persist generated code in real-time.
- **Terminal Simulation**: Basic command execution interface (expandable to real backend commands).

## Tech Stack

- **Backend**: FastAPI (Python), CrewAI (AI orchestration), OpenRouter (LLM API)
- **Frontend**: React, Monaco Editor, Mermaid (diagrams)
- **AI Models**: GPT-3.5-turbo via OpenRouter
- **Deployment**: Designed for local development; can be extended to cloud

## Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn
- OpenRouter API key (for AI models)

### Backend Setup
1. Clone or navigate to the project directory.
2. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Set up environment variables:
   - Create a `.env` file with:
     ```
     OPENROUTER_API_KEY=your_api_key_here
     ```
4. Run the backend:
   ```
   python main.py
   ```
   Or with uvicorn:
   ```
   uvicorn main:app --reload
   ```

### Frontend Setup
1. Navigate to the frontend directory:
   ```
   cd frontend
   ```
2. Install dependencies:
   ```
   npm install
   ```
3. Start the development server:
   ```
   npm run dev
   ```
4. Open your browser to `http://localhost:5173` (or the port shown).

## Usage

1. **Start a Project**: Enter a project name and description on the landing page.
2. **Navigate Phases**: Use the sidebar to move through Requirement, Design, Coding, Testing, and Deployment.
3. **Iterate**: For each phase, review AI output, approve to proceed, or modify with changes.
4. **Code Editing**: In the Coding phase, use the in-browser IDE to edit generated files, create new ones, and save changes.
5. **Testing**: Run tests in the Testing phase (backend executes npm test).
6. **Deployment**: Get deployment guidance for your MERN app.

## Project Structure

```
├── main.py                 # FastAPI backend
├── agents.py               # AI agent definitions
├── crew.py                 # CrewAI orchestration
├── tasks.py                # Task definitions for each phase
├── requirements.txt        # Python dependencies
├── frontend/               # React frontend
│   ├── src/
│   │   ├── App.jsx         # Main app component
│   │   ├── index.css       # Styles
│   │   └── ...
│   ├── package.json        # Node dependencies
│   └── vite.config.js      # Vite config
├── output/                 # Generated files (created at runtime)
└── README.md               # This file
```

## API Endpoints

- `GET /`: Home message
- `POST /start`: Start a new project
- `GET /phase/{phase}`: Get output for a phase
- `POST /feedback`: Approve/modify a phase
- `POST /save_file`: Save edited file to disk
- `GET /download`: Download generated project as ZIP
- Other endpoints for running code/tests (if enabled)

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make changes and test thoroughly.
4. Submit a pull request.

## License

MIT License - see LICENSE file for details.

## Notes

- The AI models require an OpenRouter API key for full functionality.
- File saving persists to the backend's `output/` directory.
- Expand the terminal for real command execution by adding backend endpoints.
- For production, secure API keys and add authentication.