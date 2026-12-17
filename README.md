# 🧠 ResearchAgent – Autonomous AI Research Assistant

**ResearchAgent** is an agentic AI system that automates academic literature workflows using IBM Granite foundation models and the arXiv API. Given a natural-language research question, it refines the query, retrieves relevant papers, generates concise summaries and formatted citations, proposes research hypotheses, and compiles a structured research report.

> Developed collaboratively during the **IBM SkillsBuild AICTE Internship** (Edunet Foundation & IBM Cloud).

---

## Overview

Conducting early-stage literature reviews involves iterative searching, abstract screening, citation formatting, and synthesis. ResearchAgent automates these steps behind a FastAPI backend and React web interface, offering both a structured literature pipeline (`/search`) and an autonomous plan-execute-reflect agent (`/agent`).

---

## Key Features

- **Query Refinement:** Rewrites broad user questions into targeted academic search queries using IBM Granite.
- **arXiv Paper Retrieval:** Fetches relevant papers, abstracts, authors, and publication links directly from arXiv.
- **Automated Summarization & Citations:** Condenses abstracts into crisp takeaways and generates **APA**, **IEEE**, and **BibTeX** citations.
- **Hypothesis & Report Drafting:** Synthesizes literature into a proposed hypothesis and a multi-section report (Introduction, Related Work, Hypothesis, Conclusion).
- **Autonomous Reflection Loop (`/agent`):** Breaks questions into tool steps, evaluates outputs via LLM self-reflection, and retries failed steps up to safe bounds.

---

## System Workflow

```text
Research Query
       │
       ▼
Query Refinement (IBM Granite)
       │
       ▼
arXiv Paper Retrieval
       │
       ▼
Abstract Summarization
       │
       ▼
Citation Formatting (APA • IEEE • BibTeX)
       │
       ▼
Hypothesis Generation
       │
       ▼
Self-Reflection (/agent) & Structured Report
```

### Modular Toolset (`backend/tools/`)

| Tool | Functionality |
|---|---|
| `rewrite` | Refines user queries to improve academic search relevance. |
| `search` | Fetches relevant papers from arXiv. |
| `summarize` | Condenses research abstracts into concise summaries. |
| `citation` | Generates citations in APA, IEEE, and BibTeX formats. |
| `hypothesis` | Proposes research hypotheses grounded in retrieved literature. |
| `report` | Drafts structured reports (Introduction, Related Work, Hypothesis, Conclusion). |
| `reflect` | Evaluates step outputs and guides bounded retry logic. |

---

## Tech Stack

- **Backend:** Python 3.10+, FastAPI, Uvicorn, IBM watsonx.ai (`ibm/granite-3-8b-instruct`)
- **Frontend:** React, Tailwind CSS
- **Data Source:** [arXiv API](https://arxiv.org/help/api/)

---

## Getting Started

### 1. Backend Setup

```bash
git clone https://github.com/Akhil-0190/research-agent.git
cd research-agent/backend

python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Fill in IBM_API_KEY and WATSONX_PROJECT_ID (and optional WATSONX_REGION)

uvicorn main:app --reload --port 8000
```

**API Endpoints:**
- `GET /search?q=<research question>` — Structured search, summarization, citation, hypothesis, and report pipeline (used by the React UI).
- `GET /agent?q=<research question>` — Autonomous planning and self-reflection agent returning plan steps, thought log, and results.

### 2. Frontend Setup

```bash
cd research-agent/frontend
npm install
npm start
```

Open `http://localhost:3000`. Set `REACT_APP_API_BASE` if running the backend on a non-default URL.

---

## Screenshots

![Screenshot 1](image%201.jpg)
![Screenshot 2](image%202.jpg)
![Screenshot 3](image%203.jpg)
![Screenshot 4](image%204.jpg)

---

## Acknowledgements

- **IBM SkillsBuild & IBM watsonx.ai** for Granite foundation model access.
- **Edunet Foundation** for internship mentorship.
- **arXiv** for open academic paper metadata access.

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
