# Test-1 Project

## Overview
This project consists of a backend API (FastAPI) and a frontend (Streamlit) for a full-stack Python application.

- **Backend:** FastAPI app located in `backend/app/main.py`
- **Frontend:** Streamlit app located in `frontend/app.py`

## Project Structure
```
pyproject.toml
backend/
    app/
        __init__.py
        agent.py
        config.py
        graph.py
        main.py
        schemas.py
        __pycache__/
frontend/
    app.py
```

## Setup
1. **Install dependencies**
   ```bash
   uv sync
   ```

2. **Start Backend API**
   ```bash
   uv run uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
   ```

3. **Start Streamlit Frontend**
   ```bash
   uv run streamlit run frontend/app.py
   ```

## Docker
Build and run the project with Docker:

```bash
# Build the Docker image
docker build -t test-1 .

# Run the container
docker run -p 8000:8000 test-1
```

## Development Notes
- Python 3.11 is recommended.
- All dependencies are managed via `uv` and `pyproject.toml`.
- Backend runs on port 8000 by default.
- Adjust Dockerfile and commands as needed for your environment.

## License
MIT License
