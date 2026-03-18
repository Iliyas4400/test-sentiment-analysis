from __future__ import annotations

from typing import TypedDict

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langgraph.graph import END, StateGraph
from pydantic import BaseModel, Field

from .config import OPENAI_API_KEY, OPENAI_MODEL


class SummaryOutput(BaseModel):
    summary_lines: list[str] = Field(
        ...,
        description="Exactly four short summary lines.",
        min_length=4,
        max_length=4,
    )


class SummaryState(TypedDict):
    text: str
    summary_lines: list[str]


def _build_chain() -> tuple[ChatPromptTemplate, ChatOpenAI]:
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
You are a precise summarizer.
Return exactly four short summary lines that capture the key ideas.
""".strip(),
            ),
            (
                "human",
                """
Text:
{text}
""".strip(),
            ),
        ]
    )

    llm = ChatOpenAI(
        model=OPENAI_MODEL,
        api_key=OPENAI_API_KEY,
        temperature=0.2,
    )

    return prompt, llm


_prompt, _llm = _build_chain()
_chain = _prompt | _llm.with_structured_output(SummaryOutput)


def summarize_node(state: SummaryState) -> SummaryState:
    result: SummaryOutput = _chain.invoke({"text": state["text"]})
    return {
        "text": state["text"],
        "summary_lines": result.summary_lines,
    }


def build_graph():
    graph = StateGraph(SummaryState)
    graph.add_node("summarize", summarize_node)
    graph.set_entry_point("summarize")
    graph.add_edge("summarize", END)
    return graph.compile()


GRAPH = build_graph()


def summarize(text: str) -> str:
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY is not set")

    result = GRAPH.invoke({"text": text})
    lines = [line.strip() for line in result.get("summary_lines", []) if line.strip()]
    if len(lines) < 4:
        lines = lines + [""] * (4 - len(lines))
    return "\n".join(lines[:4]).strip()
