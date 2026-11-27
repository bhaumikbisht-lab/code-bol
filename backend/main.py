"""Code Bol — backend.

FastAPI service. One endpoint does the work:
  POST /api/solve  {problem} -> {code, explanation, mode}

If GEMINI_API_KEY is set, the problem goes to Gemini (live mode).
If not, the backend answers from high-quality canned responses
(demo mode) so the app starts and fully works with ZERO secrets.
"""

import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from demo import EXAMPLES, solve_demo
from gemini import gemini_configured, solve_with_gemini

app = FastAPI(title="Code Bol API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class SolveRequest(BaseModel):
    problem: str


class ExplanationLine(BaseModel):
    line: int
    text: str


class SolveResponse(BaseModel):
    problem: str
    code: str
    explanation: list[ExplanationLine]
    mode: str  # "live" | "demo"
    note: str | None = None


@app.get("/api/health")
def health():
    live = gemini_configured()
    return {
        "status": "ok",
        "gemini": live,
        "mode": "live" if live else "demo",
    }


@app.get("/api/examples")
def examples():
    return {"examples": [{"id": e["id"], "label": e["label"], "problem": e["problem"]} for e in EXAMPLES]}


@app.post("/api/solve", response_model=SolveResponse)
async def solve(req: SolveRequest):
    problem = (req.problem or "").strip()
    if not problem:
        return SolveResponse(
            problem="",
            code="# Koi problem nahi mili.",
            explanation=[ExplanationLine(line=1, text="Pehle mic pe bolo ya ek example chuno, phir solve dabao.")],
            mode="demo",
            note="Empty problem.",
        )

    if gemini_configured():
        try:
            result = await solve_with_gemini(problem)
            return SolveResponse(problem=problem, mode="live", **result)
        except Exception as exc:  # fall back to demo instead of failing
            print(f"Gemini failed, falling back to demo mode: {exc}")
            result = solve_demo(problem)
            return SolveResponse(
                problem=problem,
                mode="demo",
                note="Gemini se jawab nahi mila, isliye demo mode ka jawab dikhaya ja raha hai.",
                **result,
            )

    result = solve_demo(problem)
    return SolveResponse(
        problem=problem,
        mode="demo",
        note="Demo mode: Gemini API key nahi lagi hai, isliye ready-made jawab dikhaya ja raha hai. Live mode ke liye GEMINI_API_KEY set karo.",
        **result,
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
