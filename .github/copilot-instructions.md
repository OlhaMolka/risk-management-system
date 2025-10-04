# Copilot Instructions for Risk Management System

## Overview
This project is a two-part application for risk management, consisting of a Python backend and a JavaScript frontend. The workspace is organized as follows:
- `backend/`: Python FastAPI (or similar) service
- `frontend/`: JavaScript/Node.js frontend (framework not specified)

## Architecture
- **Backend (`backend/`)**: Contains `main.py` as the entry point. All backend logic, APIs, and business rules reside here. Dependencies are managed via `requirements.txt`.
- **Frontend (`frontend/`)**: Contains `package.json` for dependency management. The main frontend code is expected here, but the framework (React, Vue, etc.) is not specified in the provided context.

## Developer Workflows
- **Backend**:
  - Start server: `uvicorn main:app --reload` (assumed FastAPI)
  - Install dependencies: `pip install -r requirements.txt`
  - Python files are in `backend/`. Do not place frontend code here.
- **Frontend**:
  - Install dependencies: `npm install` in `frontend/`
  - Start frontend (if React): `npm start` or `npm run dev` (check for scripts in `package.json`)
  - All frontend code and assets should be in `frontend/`.

## Conventions & Patterns
- Keep backend and frontend code strictly separated.
- Backend API endpoints should be defined in `main.py` or submodules in `backend/`.
- Frontend should communicate with backend via HTTP requests (fetch/axios).
- Use `requirements.txt` for Python dependencies and `package.json` for Node dependencies.
- Do not mix Python and JavaScript code in the same directory.

## Integration Points
- Frontend communicates with backend via REST API (default assumption).
- Ensure CORS is enabled in backend if frontend and backend run on different ports.
- Update both `requirements.txt` and `package.json` when adding dependencies.

## Examples
- To add a backend route, edit `backend/main.py`.
- To add a frontend page/component, edit files in `frontend/`.
- To install a Python package: `pip install <package> && pip freeze > backend/requirements.txt`
- To install a Node package: `npm install <package>` in `frontend/`

## Key Files
- `backend/main.py`: Backend entry point and API definitions
- `backend/requirements.txt`: Python dependencies
- `frontend/package.json`: Node.js dependencies and scripts

---
**If any conventions or workflows are unclear, please provide feedback so this guide can be improved.**
