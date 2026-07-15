# Autonomous Research Agent

An end-to-end multi-agent research pipeline built with FastAPI, LangGraph, Ollama, and SQLite memory.

The system takes a topic, creates a research plan, generates findings, writes a report, critiques the draft, and saves a final report file.

## Features

- Multi-agent workflow using LangGraph state orchestration
- Topic memory persistence with SQLite (`data/memory.db`)
- LLM-powered planning, writing, and reflection via Ollama (`llama3.1`)
- Simulated web research tool for repeatable local testing
- FastAPI interface with a `/research` endpoint
- Automatic final report export to `data/outputs/`

## Architecture

The workflow runs in this sequence:

1. Planner agent
2. Executor agent
3. Writer agent
4. Reflector agent
5. Save report step

State is passed through each node using a shared `ResearchState` object.

## Project Structure

```text
autonomous-research-agent/
	agents/
		executor.py
		graph.py
		planner.py
		reflector.py
		writer.py
	app/
		main.py
	data/
		outputs/
	memory/
		memory_store.py
	reports/
		report_writer.py
	tools/
		calculator_tool.py
		file_tool.py
		llm_tool.py
		search_tool.py
	requirements.txt
	README.md
```

## Requirements

- Python 3.14
- Ollama installed and available in PATH
- Ollama model: `llama3.1`

## Setup

1. Create and activate a Python 3.14 virtual environment.

Windows PowerShell:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies.

```powershell
pip install -r requirements.txt
```

3. Pull the Ollama model.

```powershell
ollama pull llama3.1
```

4. Ensure Ollama is running.

```powershell
ollama serve
```

## Run the API

From the project root:

```powershell
uvicorn app.main:app --reload
```

Default local URL: `http://127.0.0.1:8000`

## API Endpoints

### Health Check

`GET /`

Response:

```json
{
	"message": "Autonomous Research Agent is running"
}
```

### Run Research

`POST /research`

Request body:

```json
{
	"topic": "AI agents in enterprise operations"
}
```

Example using PowerShell:

```powershell
Invoke-RestMethod -Method Post \
	-Uri "http://127.0.0.1:8000/research" \
	-ContentType "application/json" \
	-Body '{"topic":"AI agents in enterprise operations"}'
```

Example response shape:

```json
{
	"topic": "AI agents in enterprise operations",
	"plan": ["1. ...", "2. ..."],
	"findings": [
		{
			"title": "...",
			"source": "...",
			"summary": "...",
			"relevance_score": 5.6
		}
	],
	"reflection_notes": "...",
	"final_report": "...",
	"output_path": "data/outputs/ai_agents_in_enterprise_operations_research_report.txt"
}
```

## Outputs and Persistence

- Final reports are saved to `data/outputs/`.
- Memory records are stored in SQLite at `data/memory.db`.
- The planner reads up to the latest 10 topic-related memory entries before generating a new plan.

## Key Components

- `agents/planner.py`: Builds a 5-step plan from topic plus past memory.
- `agents/executor.py`: Uses search results and computes relevance scores.
- `agents/writer.py`: Produces a structured business-style draft report.
- `agents/reflector.py`: Critiques draft quality and appends reflection output.
- `agents/graph.py`: Defines and runs the LangGraph pipeline.
- `reports/report_writer.py`: Writes final report to disk and sets output path.
- `memory/memory_store.py`: Initializes and manages SQLite memory operations.
- `tools/llm_tool.py`: Sends prompts to Ollama.
- `tools/search_tool.py`: Simulated search provider used by the executor.

