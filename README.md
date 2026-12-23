# Multi-Agent Research System

An AI-powered research automation system built with **Python, LangGraph, Groq, and Tavily**. It uses five specialized AI agents working sequentially to research a topic, analyze findings, verify claims, generate a structured report, and review the final output.

## Architecture

The system follows a sequential multi-agent architecture orchestrated by LangGraph.

```text
             USER QUERY
                 |
                 v
          +--------------+
          |  RESEARCHER  |
          | Web Research |
          +--------------+
                 |
                 v
          +--------------+
          |   ANALYST    |
          | Data Analysis|
          +--------------+
                 |
                 v
          +--------------+
          | FACT CHECKER |
          | Verification |
          +--------------+
                 |
                 v
          +--------------+
          |    WRITER    |
          | Report       |
          | Generation   |
          +--------------+
                 |
                 v
          +--------------+
          |   REVIEWER   |
          | Quality Check|
          +--------------+
                 |
                 v
           FINAL REPORT
                 |
                 v
                END
```

## AI Agents

| Agent | Responsibility |
|---|---|
| Researcher | Searches the web and collects relevant information using Tavily. |
| Analyst | Analyzes research findings and identifies important insights. |
| Fact Checker | Independently verifies important claims against available information. |
| Writer | Generates a structured research report using the collected findings. |
| Reviewer | Evaluates the report for accuracy, clarity, completeness, and organization. |

## Tech Stack

- **Python** – Core programming language.
- **LangGraph** – Multi-agent workflow orchestration.
- **LangChain** – LLM integration and agent components.
- **Groq** – LLM inference provider.
- **GPT-OSS-120B** – Language model used for agent reasoning and generation.
- **Tavily** – Web search and information retrieval.
- **Pydantic** – Structured data validation where required.
- **Docker** – Application containerization and deployment.

## Project Structure

```text
multi_agent_research/
│
├── agents/
│   ├── __init__.py
│   ├── researcher.py
│   ├── analyst.py
│   ├── fact_checker.py
│   ├── writer.py
│   └── reviewer.py
│
├── graph/
│   ├── __init__.py
│   ├── state.py
│   └── workflow.py
│
├── tools/
│   ├── __init__.py
│   └── web_search.py
│
├── config.py
├── main.py
├── token_tracker.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── .env
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd multi_agent_research
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Obtain API credentials from:

- Groq: https://console.groq.com/
- Tavily: https://tavily.com/

**Security:** Never upload your `.env` file or expose API keys publicly.

### 5. Run the application

```bash
python main.py
```

Enter a research topic when prompted.

Example:

```text
What would you like to research? 
Latest developments in artificial intelligence
```

The agents will execute sequentially and generate a final research report.

## Token Usage Tracking

The project includes a custom token-tracking module.

It records:

- Input tokens per agent.
- Output tokens per agent.
- Total tokens per agent.
- Overall token consumption.

A usage summary is displayed after the research workflow completes.

## Docker Deployment

### 1. Build the Docker image

```bash
docker build -t multi-agent-research .
```

### 2. Run the container

```bash
docker run -it --rm --env-file .env multi-agent-research
```

### 3. Verify running containers

```bash
docker ps
```

Docker Desktop must be running before executing these commands.

## Key Features

- Sequential multi-agent collaboration.
- Automated web research.
- AI-powered analysis.
- Independent fact-checking stage.
- Structured research report generation.
- Automated report quality review.
- Token usage monitoring.
- Docker-based containerization.

## Future Improvements

Potential extensions include:

- Persistent research history.
- Parallel research agents.
- Human-in-the-loop approval.
- API-based access.
- Web interface for report generation.
- More advanced source verification.
- Cloud deployment and scalability