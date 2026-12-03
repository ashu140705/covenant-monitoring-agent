from typing import Any, TypedDict

from langgraph.graph import StateGraph, START, END


class CovenantState(TypedDict, total=False):
    letter_text: str
    financial: dict[str, Any]

    extract_limits_fn: Any
    extract_cure_clause_fn: Any
    calculate_ratios_fn: Any

    limits: dict[str, float]
    cure_clause: str
    ratios: dict[str, float]
    scorecard: list[dict[str, str]]
    breaches: list[dict[str, str]]


def extract_node(state: CovenantState) -> dict:
    """Extract covenant limits and cure clause from the sanction letter."""
    limits = state["extract_limits_fn"](state["letter_text"])
    cure_clause = state["extract_cure_clause_fn"](state["letter_text"])

    return {
        "limits": limits,
        "cure_clause": cure_clause,
    }


def calculate_node(state: CovenantState) -> dict:
    """Calculate ratios using the existing validated calculation function."""
    ratios = state["calculate_ratios_fn"](state["financial"])
    return {"ratios": ratios}


def compliance_node(state: CovenantState) -> dict:
    """Compare calculated ratios with the extracted covenant limits."""
    scorecard = []
    breaches = []

    for covenant, actual in state["ratios"].items():
        limit = state["limits"][covenant]

        if covenant == "Debt-to-Equity":
            compliant = actual <= limit
            requirement = f"Maximum {limit:.2f}"
        else:
            compliant = actual >= limit
            requirement = f"Minimum {limit:.2f}"

        row = {
            "Covenant": covenant,
            "Required": requirement,
            "Actual": f"{actual:.2f}",
            "Status": "Compliant" if compliant else "Breach",
        }

        scorecard.append(row)

        if not compliant:
            breaches.append(row)

    return {
        "scorecard": scorecard,
        "breaches": breaches,
    }


def build_covenant_graph():
    graph = StateGraph(CovenantState)

    graph.add_node("extract", extract_node)
    graph.add_node("calculate", calculate_node)
    graph.add_node("compliance", compliance_node)

    graph.add_edge(START, "extract")
    graph.add_edge("extract", "calculate")
    graph.add_edge("calculate", "compliance")
    graph.add_edge("compliance", END)

    return graph.compile()


covenant_graph = build_covenant_graph()