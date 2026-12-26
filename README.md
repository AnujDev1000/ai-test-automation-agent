# TestPilot – AI-Powered Test Automation Agent

\<p align="center">   \<strong>Transform natural-language requirements into automated browser tests using Generative AI.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.11+-blue?logo=python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)" />   \<img src="[https://img.shields.io/badge/React-Frontend-61DAFB?logo=react](https://img.shields.io/badge/React-Frontend-61DAFB?logo=react)" />   \<img src="[https://img.shields.io/badge/Playwright-Automation-2EAD33?logo=playwright](https://img.shields.io/badge/Playwright-Automation-2EAD33?logo=playwright)" />   \<img src="[https://img.shields.io/badge/Google%20Gemini-Generative%20AI-4285F4?logo=google](https://img.shields.io/badge/Google%20Gemini-Generative%20AI-4285F4?logo=google)" /> \</p>

## Overview

**TestPilot** is an AI-powered web test automation platform that converts natural-language testing requirements into structured test cases, executes them using Playwright, and analyzes failures using Google Gemini.

Traditional test automation requires engineers to manually write and maintain test scripts. TestPilot explores how Generative AI can simplify this process by allowing users to describe what they want to test instead of writing every test case manually.

Users provide an application URL and testing requirements through a React dashboard. The backend generates structured test scenarios, executes browser actions, captures failure screenshots, and provides AI-generated root causes and suggested fixes.

## Key Features

### 1. AI-Powered Test Case Generation

- Converts natural-language requirements into structured test scenarios.
- Uses Google Gemini through LangChain.
- Validates generated test plans using Pydantic models.
- Supports positive and negative testing scenarios where applicable.

### 2. Browser Test Automation

- Executes generated test steps using Playwright.
- Supports browser navigation, element interaction, and UI assertions.
- Captures screenshots when test steps fail.
- Records individual test execution results.

### 3. AI-Powered Failure Analysis

- Analyzes failed test executions using Google Gemini.
- Identifies the failed step and likely root cause.
- Provides practical suggested fixes.
- Processes multiple failed tests through a consolidated analysis request.

### 4. Workflow Orchestration

- Uses LangGraph to organize the testing workflow.
- Coordinates test generation, browser execution, and failure analysis.
- Maintains structured execution results throughout the workflow.

### 5. Interactive Dashboard

- React-based user interface.
- Accepts application URLs and natural-language requirements.
- Displays total, passed, and failed test counts.
- Provides individual test execution details.
- Displays failure screenshots and AI-generated analysis.

### 6. URL Validation and Security

- Validates target URLs before browser execution.
- Restricts unsupported URL schemes and potentially unsafe destinations.
- Includes browser request validation to reduce access to internal network resources.

## Application Screenshots

### Dashboard

The dashboard allows users to enter an application URL and describe testing requirements.



### Test Execution Details

Displays generated test cases, individual execution steps, and pass/fail status.



### AI Failure Analysis

Displays the failed step, AI-identified root cause, and suggested resolution.



## System Architecture

```text
                 USER
                   |
                   v
            REACT DASHBOARD
                   |
                   v
              FASTAPI
                   |
                   v
           URL VALIDATION
                   |
                   v
           LANGGRAPH WORKFLOW
                   |
          +--------+--------+
          |                 |
          v                 v
     TEST GENERATOR    PLAYWRIGHT
          |                 |
          v                 v
      GOOGLE GEMINI     BROWSER
          |                 |
          v                 v
    STRUCTURED TESTS   TEST EXECUTION
                            |
                            v
                     EXECUTION RESULTS
                            |
                            v
                     FAILURE ANALYZER
                            |
                            v
                       GOOGLE GEMINI
                            |
                            v
                  ROOT CAUSE AND FIX
                            |
                            v
                     REACT DASHBOARD
```

## Technology Stack

| Category               | Technologies        |
| ---------------------- | ------------------- |
| Programming Languages  | Python, JavaScript  |
| Backend Framework      | FastAPI             |
| Frontend               | React, Tailwind CSS |
| Generative AI          | Google Gemini       |
| LLM Integration        | LangChain           |
| Workflow Orchestration | LangGraph           |
| Browser Automation     | Playwright          |
| Data Validation        | Pydantic            |
| API Testing            | Postman             |
| Version Control        | Git, GitHub         |

## Project Structure

```text
ai-test-automation-agent/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── test_generator.py
│   │   │   ├── browser_executor.py
│   │   │   ├── test_workflow.py
│   │   │   ├── failure_analyzer.py
│   │   │   └── url_security.py
│   │   │
│   │   ├── models/
│   │   │   └── test_models.py
│   │   │
│   │   ├── routes/
│   │   │   └── test_routes.py
│   │   │
│   │   └── main.py
│   │
│   ├── reports/
│   │   └── screenshots/
│   │
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
│
├── screenshots/
│   ├── dashboard.png
│   ├── test-details.png
│   └── failure-analysis.png
│
├── .gitignore
└── README.md
```

## Getting Started

Follow these steps to run TestPilot locally.

### Prerequisites

- Python 3.11 or higher
- Node.js and npm
- Google Gemini API key
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/AnujDev1000/ai-test-automation-agent.git

cd ai-test-automation-agent
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Install the Playwright Chromium browser:

```bash
playwright install chromium
```

### 3. Configure Environment Variables

Create a `.env` file inside the `backend` directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 4. Start the Backend Server

From the `backend` directory:

```bash
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

Open the Vite URL displayed in your terminal, usually:

```text
http://localhost:5173
```

## API Usage

TestPilot exposes an API endpoint to initiate automated testing.

**Endpoint**

```http
POST /api/run-tests
```

**Example Request**

```json
{
  "url": "https://www.saucedemo.com/",
  "requirements": [
    "Verify that the login page is displayed.",
    "Verify login with valid credentials.",
    "Verify that products are displayed after login.",
    "Verify that a product can be added to the cart."
  ]
}
```

**Workflow**

1. The API receives the application URL and testing requirements.
2. The URL is validated.
3. Gemini generates structured test scenarios.
4. Pydantic validates the generated test plan.
5. LangGraph orchestrates browser test execution.
6. Playwright executes the test steps.
7. Failed tests are analyzed using Gemini.
8. Execution results and failure insights are returned to the dashboard.

## Implementation Highlights

- Structured AI output using Pydantic models.
- LLM integration through LangChain.
- Multi-stage workflow orchestration using LangGraph.
- Browser automation using Playwright.
- Consolidated AI failure analysis for multiple failed tests.
- Screenshot capture for failed browser actions.
- FastAPI backend and React frontend integration.
- URL validation and browser request security checks.

## Future Enhancements

The following features are planned but are not yet part of the current implemented workflow:

- **RAG with ChromaDB:** Store historical test failures and retrieve semantically similar failures to provide additional context to AI analysis.
- **Execution History:** Persist test runs and provide historical reporting.
- **Self-Healing Automation:** Improve locator recovery when UI elements change.
- **Advanced Reporting:** Add trend analysis and execution insights.
- **CI/CD Integration:** Integrate automated test execution into CI/CD pipelines.

## Learning Outcomes

This project explores practical applications of Generative AI in software testing, including:

- Building LLM-powered applications using LangChain.
- Designing structured AI outputs with Pydantic.
- Orchestrating multi-step workflows using LangGraph.
- Integrating LLMs with browser automation.
- Building REST APIs using FastAPI.
- Connecting a React frontend with an AI-powered backend.
- Applying AI to test failure analysis and debugging.

## Author

**Anuj Jadhav**

QA Automation Engineer | Java | Python | Playwright | Generative AI

GitHub: [AnujDev1000](https://github.com/AnujDev1000)

Project: [AI Test Automation Agent – TestPilot](https://github.com/AnujDev1000/ai-test-automation-agent)

---

\<p align="center">
&#x20; \<strong>TestPilot – Making web test automation smarter with Generative AI.\</strong>
\</p>
