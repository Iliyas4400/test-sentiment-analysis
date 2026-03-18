from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import MAX_INPUT_CHARS, OPENAI_API_KEY
from .graph import GRAPH
from .schemas import AnalyzeRequest, AnalyzeResponse

app = FastAPI(title="LangGraph Summary + Sentiment API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/")
async def root():
    return {
        "message": "LangGraph Summary + Sentiment API is running.",
        "endpoints": ["/health", "/analyze"],
    }


@app.get("/favicon.ico")
async def favicon():
    return {"detail": "no favicon"}


@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest) -> AnalyzeResponse:
    if not OPENAI_API_KEY:
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY is not set")

    text = request.text.strip()
    if len(text) > MAX_INPUT_CHARS:
        raise HTTPException(
            status_code=400,
            detail=f"Input too long. Max {MAX_INPUT_CHARS} characters.",
        )

    try:
        result = GRAPH.invoke({"text": text})
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    summary_lines = result.get("summary_lines", []) or []
    summary_lines = [line.strip() for line in summary_lines if line.strip()]

    # Ensure exactly four lines in output
    if len(summary_lines) < 4:
        summary_lines = summary_lines + [""] * (4 - len(summary_lines))
    summary_lines = summary_lines[:4]

    return AnalyzeResponse(
        summary="\n".join(summary_lines).strip(),
        sentiment=result.get("sentiment", ""),
        highlights=result.get("highlights", []) or [],
    )
