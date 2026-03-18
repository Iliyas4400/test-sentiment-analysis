
# Test-1 Project

## What It Takes
- **Python 3.11+**
- **uv** for dependency management
- **Docker** (optional, for containerized deployment)
- **FastAPI** for backend API
- **Streamlit** for frontend UI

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
frontend/
    app.py
```

## Setup Instructions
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

## Docker Usage
Build and run the project in a container:
```bash
# Build the Docker image
docker build -t test-1 .
# Run the container
docker run -p 8000:8000 test-1
```

## What You Get (Output)
- **Backend API:**
  - RESTful endpoints served at `http://localhost:8000`
  - Interactive API docs at `http://localhost:8000/docs`
- **Frontend App:**
  - Streamlit web interface at `http://localhost:8501` (default)
  - Connects to backend for data and operations

## Professional Notes
- All dependencies are managed via `uv` and `pyproject.toml`.
- Backend and frontend are decoupled for flexibility.
- Dockerfile provided for easy deployment.
- MIT License.

---
For questions or contributions, open an issue or pull request.

## Development Notes
- Python 3.11 is recommended.
- All dependencies are managed via `uv` and `pyproject.toml`.
- Backend runs on port 8000 by default.
- Adjust Dockerfile and commands as needed for your environment.

## License
MIT License
