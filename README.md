# Generative AI Research Blog System

## Overview
This project is a Generative AI system with three agents:
- **Research Agent**: Finds relevant academic papers/articles for a given topic or question.
- **Summarizer Agent**: Summarizes findings in a structured way.
- **Writer Agent**: Generates a simplified, blog-style post for a general audience.

## Tech Stack
- **Backend**: Python FastAPI
- **Frontend**: React.js

## Usage
1. Enter a topic or question in the frontend UI.
2. The Research Agent finds relevant papers/articles.
3. The Summarizer Agent summarizes the findings.
4. The Writer Agent generates a blog-style post.

## Getting Started
### Backend
- Navigate to `backend/` and run the FastAPI server:
  ```bash
  uvicorn main:app --reload
  ```

### Frontend
- Navigate to `frontend/` and install dependencies:
  ```bash
  npm install
  npm start
  ```

## Project Structure
- `backend/`: FastAPI backend with agent endpoints
- `frontend/`: React.js frontend UI
- `.github/copilot-instructions.md`: Workspace instructions

---
Replace placeholder agent logic with actual implementations as needed.
