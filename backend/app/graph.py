from __future__ import annotations

from typing import Literal, TypedDict

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langgraph.graph import END, StateGraph
from pydantic import BaseModel, Field

from .config import OPENAI_API_KEY, OPENAI_MODEL


class AnalysisOutput(BaseModel):
    summary_lines: list[str] = Field(
        ...,
        description="Exactly four short summary lines.",
        min_length=4,
        max_length=4,
    )
    sentiment: Literal["positive", "neutral", "negative"]
    highlights: list[str] = Field(
        ...,
        description="3-6 short highlight sentences with emojis that justify sentiment.",
        min_length=3,
        max_length=6,
    )


class GraphState(TypedDict):
    text: str
    summary_lines: list[str]
    sentiment: str
    highlights: list[str]


def _build_chain() -> tuple[ChatPromptTemplate, ChatOpenAI]:
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
You are a precise summarizer and sentiment analyst.
Return a structured response with:
1) summary_lines: exactly four short lines.
2) sentiment: one of positive, neutral, negative.
3) highlights: 3-6 short sentences that justify the sentiment. Each line must start with an emoji.
Keep the output concise and faithful to the source.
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
_chain = _prompt | _llm.with_structured_output(AnalysisOutput)


def analyze_node(state: GraphState) -> GraphState:
    result: AnalysisOutput = _chain.invoke({"text": state["text"]})
    return {
        "text": state["text"],
        "summary_lines": result.summary_lines,
        "sentiment": result.sentiment,
        "highlights": result.highlights,
    }


def build_graph():
    graph = StateGraph(GraphState)
    graph.add_node("analyze", analyze_node)
    graph.set_entry_point("analyze")
    graph.add_edge("analyze", END)
    return graph.compile()


GRAPH = build_graph()
