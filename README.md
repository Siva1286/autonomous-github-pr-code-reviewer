# 🚀 Autonomous GitHub PR Code Reviewer

### AI-Powered Pull Request Analysis & Automated Code Review

An AI-powered code review application that analyzes GitHub Pull Requests, identifies potential code issues, and helps developers improve code quality using Large Language Models (LLMs).

---

## 📖 Overview

### The Problem

Code reviews are an essential part of software development, but manually reviewing every Pull Request can be time-consuming.

Developers and engineering teams frequently need to identify:

- Potential bugs and logical errors.
- Security vulnerabilities.
- Performance bottlenecks.
- Code quality issues.
- Maintainability problems.

Manual reviews can delay development and make it difficult to maintain consistent code quality.

### The Solution

**Autonomous GitHub PR Code Reviewer** is designed to automate code review using AI.

The application connects to GitHub, processes Pull Request changes, and uses an AI model to analyze the submitted code.

Developers can trigger a review and view the AI-generated findings through a web dashboard.

### Project Goals

- Reduce repetitive manual code review work.
- Identify potential problems earlier.
- Provide actionable code improvement suggestions.
- Improve code quality and developer productivity.
- Explore practical applications of AI in software engineering.

---

## ✨ Key Features

- **AI-Powered Code Review:** Analyze submitted code using Ollama and Llama 3.2 through LiteLLM.
- **GitHub Integration:** Connect to GitHub using a securely configured access token.
- **Pull Request Analysis:** Process code review requests using the backend review endpoint.
- **Code Issue Detection:** Identify potential bugs, security concerns, and performance issues.
- **Review Recommendations:** Generate suggestions to improve code quality.
- **Interactive Dashboard:** View review results through a React-based interface.
- **API Documentation:** Explore backend endpoints using FastAPI Swagger documentation.
- **Local AI Processing:** Run the configured language model locally using Ollama.

---

## 🏗️ System Architecture

The application follows a backend-driven architecture with a separate frontend development environment.

### Architecture Diagram

```mermaid
flowchart TD
    A[Developer] --> B[React Dashboard]
    B --> C[FastAPI Backend]
    C --> D[GitHub Integration]
    D --> E[Pull Request Data]
    E --> F[Code Review Processing]
    F --> G[LiteLLM]
    G --> H[Ollama - Llama 3.2]
    H --> I[AI Review Results]
    I --> C
    C --> B
    B --> J[Developer Views Results]
```

### Architecture Explanation

| Component | Responsibility |
|---|---|
| React Frontend | Provides the user interface and displays review results. |
| FastAPI Backend | Handles API requests and coordinates review processing. |
| GitHub Integration | Provides access to GitHub-related information. |
| LiteLLM | Provides the interface for communicating with the configured LLM. |
| Ollama | Runs the local AI model. |
| Llama 3.2 | Performs AI-based code analysis. |

---

## 🔄 Application Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Open Web Dashboard]
    B --> C[Submit Code Review Request]
    C --> D[FastAPI POST /review]
    D --> E[Process Review Request]
    E --> F[AI Analysis Using LiteLLM]
    F --> G[Ollama Llama 3.2]
    G --> H[Generate Review Results]
    H --> I[Return API Response]
    I --> J[Display Results on Dashboard]
    J --> K([End])
```

### Review Lifecycle

1. The developer opens the web dashboard.
2. A code review request is submitted.
3. The FastAPI backend receives the request.
4. The backend processes the review using the configured review components.
5. LiteLLM communicates with the locally running Ollama model.
6. The AI generates code review findings.
7. The backend returns the review response.
8. The React dashboard displays the results.

---

## 🔁 Sequence Diagram

```mermaid
sequenceDiagram
    actor Developer
    participant UI as React Dashboard
    participant API as FastAPI Backend
    participant GitHub
    participant AI as LiteLLM
    participant Ollama

    Developer->>UI: Open Dashboard
    Developer->>UI: Submit Review Request
    UI->>API: POST /review
    API->>GitHub: Retrieve Required PR Data
    GitHub-->>API: PR Information
    API->>AI: Submit Code for Analysis
    AI->>Ollama: Generate AI Review
    Ollama-->>AI: Review Response
    AI-->>API: Analysis Results
    API-->>UI: Return Review Response
    UI-->>Developer: Display Findings
```

---

## 🧰 Technology Stack

### Backend Development

| Technology | Purpose |
|---|---|
| Python 3.12 | Primary programming language |
| FastAPI | Backend REST API framework |
| Uvicorn | ASGI application server |
| Pydantic | Data validation |
| HTTPX | HTTP communication |

### Artificial Intelligence

| Technology | Purpose |
|---|---|
| LiteLLM | LLM integration layer |
| Ollama | Local language model runtime |
| Llama 3.2 | AI-powered code analysis |

### Frontend Development

| Technology | Purpose |
|---|---|
| React | Frontend UI development |
| TypeScript | Type-safe frontend development |
| Vite | Frontend development and build tooling |
| npm | Dependency management |

### Integration and Testing

| Technology | Purpose |
|---|---|
| GitHub API | GitHub integration |
| Python dotenv | Environment configuration |
| Pytest | Backend testing |

---

## 📂 Project Structure

The following represents the main application components. Refer to the actual repository for the complete directory structure.

```text
github-ai-code-reviewer/
│
├── app/
│   ├── agents/
│   │   ├── reviewer.py
│   │   └── prompts.py
│   │
│   ├── github/
│   │   └── client.py
│   │
│   ├── services/
│   │   └── diff_parser.py
│   │
│   ├── main.py
│   └── config.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.ts
│
├── tests/
│
├── .env
├── .env.example
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1. Prerequisites

Install the following tools before running the application.

| Software | Purpose |
|---|---|
| Python 3.12 | Backend execution |
| Node.js and npm | Frontend dependencies |
| Git | Version control |
| Ollama | Local AI model execution |
| GitHub Account | GitHub integration |

### 2. Clone the Repository

```bash
git clone https://github.com/Siva1286/github-ai-code-reviewer.git

cd github-ai-code-reviewer
```

### 3. Create a Python Virtual Environment

**Windows PowerShell**

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 4. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create or update the `.env` file in the project root.

```env
GITHUB_TOKEN=your_github_personal_access_token

LITELLM_MODEL=ollama/llama3.2

LITELLM_API_BASE=http://localhost:11434
```

**Important Security Notes:**

- Replace the placeholder with your own GitHub token.
- Never upload `.env` to GitHub.
- Never expose GitHub credentials in frontend code.
- Use `.env.example` to document required configuration without exposing secrets.

### 6. Configure Ollama

Install Ollama from:

https://ollama.com/

Download the configured model:

```powershell
ollama pull llama3.2
```

Verify the model:

```powershell
ollama list
```

Ensure Ollama is running before triggering an AI review.

### 7. Build the Frontend

Navigate to the frontend directory:

```powershell
cd frontend
```

Install frontend dependencies:

```powershell
npm install
```

Build the production frontend:

```powershell
npm run build
```

Return to the project root:

```powershell
cd ..
```

### 8. Start the Backend

From the project root, execute:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

The application will start on:

http://127.0.0.1:8000

---

## 🌐 Application Access

| Resource | URL |
|---|---|
| Web Dashboard | http://127.0.0.1:8000 |
| FastAPI Swagger Documentation | http://127.0.0.1:8000/docs |
| FastAPI ReDoc | http://127.0.0.1:8000/redoc |

The dashboard communicates with the backend through the existing `POST /review` endpoint and displays the results returned by that request.

The dashboard is designed to display actual API responses rather than fabricated review statistics.

---

## 💻 Frontend Development Mode

For frontend development, open another terminal.

Navigate to the frontend:

```powershell
cd frontend
```

Install dependencies if necessary:

```powershell
npm install
```

Start the Vite development server:

```powershell
npm run dev
```

Vite runs separately from FastAPI during development.

After making frontend changes, generate a production build:

```powershell
npm run build
```

FastAPI serves the built dashboard from port 8000.

---

## 📡 API Documentation

The backend uses FastAPI to provide API functionality.

### Available Documented Integration

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/review` | Submit a code review request |

### API Documentation

Interactive API documentation:

http://127.0.0.1:8000/docs

The Swagger interface can be used to inspect the endpoint, understand its request schema, submit requests, and examine responses.

### Review API Workflow

```mermaid
flowchart TD
    A[Review Request] --> B[FastAPI Endpoint]
    B --> C[Validate Request]
    C --> D[Execute Review Logic]
    D --> E[Generate AI Findings]
    E --> F[Return JSON Response]
```

---

## 🔐 Security Considerations

Security is important when integrating AI systems with GitHub repositories.

This project follows these security principles:

- GitHub tokens remain on the backend.
- Sensitive configuration is maintained through environment variables.
- API credentials must not be committed to source control.
- AI-generated findings should be validated before being presented as actionable issues.
- External API errors should be handled safely.
- Repository access should follow GitHub's permission model.

### GitHub Token Configuration

Create a GitHub Personal Access Token with the permissions required for the operations enabled by the application.

For private repositories, ensure that the token has access to the relevant repositories.

GitHub documentation:

https://docs.github.com/en/authentication

---

## 🧪 Testing

The backend uses Pytest for automated testing.

Run the test suite from the project root:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Testing helps verify individual components and identify regressions during development.

### Testing Areas

- Diff parsing.
- AI response extraction.
- JSON validation.
- Empty patch handling.
- Review logic.

---

## 📊 Practical Use Cases

### 1. Individual Developers

Analyze code changes before merging Pull Requests.

### 2. Development Teams

Assist developers with repetitive code review tasks.

### 3. AI-Assisted Software Engineering

Explore how LLMs can support software development workflows.

### 4. Learning and Experimentation

Understand practical integration between Python, FastAPI, GitHub APIs, and local language models.

---

## 🎯 Project Benefits

### Technical Benefits

- Hands-on experience with Python backend development.
- Practical implementation of FastAPI.
- Integration of local LLMs through LiteLLM.
- Experience working with GitHub APIs.
- Frontend and backend integration.
- AI response processing and validation.
- Automated backend testing.

### Business Benefits

- Potential reduction in repetitive review effort.
- Faster identification of potential code issues.
- More accessible AI-assisted development workflows.
- Improved developer productivity.

---

## 🔮 Future Enhancements

The following are planned improvement areas rather than claims of currently implemented functionality.

- Automated GitHub webhook processing.
- Direct inline Pull Request review comments.
- Repository management dashboard.
- Review history and analytics.
- Advanced security vulnerability detection.
- Support for multiple AI models.
- Multi-language code analysis.
- Docker-based deployment.
- CI/CD integration.
- Team-based review workflows.

---

## 🧹 Code Quality & Optimization

The project emphasizes maintainability and modular development.

Recommended ongoing improvements include:

- Maintain clear separation between API, GitHub integration, and AI review logic.
- Validate all incoming requests.
- Handle AI service failures gracefully.
- Prevent sensitive credentials from appearing in logs.
- Add integration tests for external services.
- Optimize large code diff processing.
- Keep frontend and backend dependencies updated.
- Maintain consistent error response formats.

---

## 📸 Screenshots

Screenshots of the actual application can be added here.

Suggested screenshots:

1. Main dashboard.
2. Code review request interface.
3. AI-generated review results.
4. Swagger API documentation.
5. Example GitHub Pull Request analysis.

---

## 🤝 Contribution Guide

Contributions and suggestions are welcome.

To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Run the automated tests.
5. Commit your changes.
6. Open a Pull Request describing your improvements.

Example:

```bash
git checkout -b feature/new-feature

git add .

git commit -m "Add new feature"

git push origin feature/new-feature
```

---

## 📜 License

No license has been specified yet.

A suitable open-source license can be added after deciding the intended usage and distribution terms.

---

## 👨‍💻 Author

**Deepak P.**

B.Tech – Artificial Intelligence and Data Science

Interested in Backend Development, Artificial Intelligence, Python, and AI-powered applications.

**GitHub:** https://github.com/Siva1286

**LinkedIn:** https://linkedin.com/in/deepak-p-

---

## ⭐ Support

If you find this project interesting, consider giving the repository a star ⭐.

Feedback, suggestions, and contributions are appreciated.

---

**Built with Python, FastAPI, React, LiteLLM, Ollama, and Llama 3.2.**

*Exploring the future of AI-powered software engineering.*
