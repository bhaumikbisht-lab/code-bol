"""Gemini client (live mode) — plain REST, no extra SDK needed.

Reads GEMINI_API_KEY from the environment only. Never hardcode a key.
Model is configurable via GEMINI_MODEL (default: gemini-2.5-flash).
"""

import json
import os
import re

import httpx

API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")

PROMPT = """You are Code Bol, a friendly coding tutor for first-year Indian engineering students who think in Hindi/Hinglish.

The student asked (in Hindi, Hinglish or English):
{problem}

Return ONLY valid JSON, no markdown fences, no extra text:
{{"code": "<working Python 3 code, short and beginner friendly>", "explanation": [{{"line": 1, "text": "<one short Hinglish sentence explaining that code line>"}}]}}

Rules:
- The code must actually run and solve the problem. Keep it under 15 lines. Use input() where the problem needs a value from the user. Use simple variable names.
- "explanation" must have exactly one entry per NON-EMPTY code line, in order, line numbers starting at 1.
- Each explanation is ONE short sentence in simple Hinglish (Hindi written in Roman letters), like a friendly senior explaining to a junior. No jargon without a simple meaning. Example style: "input() se user se number maanga, aur int() se use number me badla."
- Do not add anything outside the JSON object.
"""


def gemini_configured() -> bool:
    return bool(API_KEY)


def _strip_fences(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def _align_explanation(code: str, explanation: list) -> list:
    """One explanation per non-empty code line; pad or trim to match."""
    lines = [ln for ln in code.splitlines() if ln.strip()]
    aligned = []
    for i, _line in enumerate(lines):
        if i < len(explanation):
            text = str(explanation[i].get("text", "")).strip()
            if not text:
                text = "Ye line code ko aage badhati hai."
        else:
            text = "Ye line code ko aage badhati hai."
        aligned.append({"line": i + 1, "text": text})
    return aligned


async def solve_with_gemini(problem: str) -> dict:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    payload = {
        "contents": [{"parts": [{"text": PROMPT.format(problem=problem)}]}],
        "generationConfig": {"temperature": 0.3, "maxOutputTokens": 1500},
    }
    async with httpx.AsyncClient(timeout=45) as client:
        response = await client.post(url, params={"key": API_KEY}, json=payload)
        response.raise_for_status()
        data = response.json()

    text = data["candidates"][0]["content"]["parts"][0]["text"]
    parsed = json.loads(_strip_fences(text))
    code = str(parsed["code"]).strip()
    if not code:
        raise ValueError("Gemini returned empty code")
    return {
        "code": code,
        "explanation": _align_explanation(code, parsed.get("explanation") or []),
    }
