
from typing import TypedDict, Optional, Any
from app.agents.medical_safety_agent import screen_health_question
from langgraph.graph import StateGraph, START, END


# =====================================
# LANGGRAPH STATE
# =====================================

class HealthGraphState(TypedDict):
    question: str
    assessment: Optional[Any]
    assessments: list[Any]

    safety_check: Optional[dict]
    symptom_analysis: Optional[dict]
    life_stage_analysis: Optional[dict]
    wellness_recommendations: Optional[dict]
    health_trends: Optional[dict]

    assistant_response: Optional[dict]


# =====================================
# MEDICAL SAFETY NODE
# =====================================

def medical_safety_node(state: HealthGraphState):
    from app.agents.medical_safety_agent import (
        screen_health_question
    )

    safety_result = screen_health_question(
        state.get("question", "")
    )

    return {
        "safety_check": safety_result
    }


# =====================================
# CONDITIONAL ROUTING
# =====================================

def route_after_safety(state: HealthGraphState):

    safety_check = state.get("safety_check") or {}

    if safety_check.get("urgent_warning_detected"):
        return "stop"

    return "continue"


# =====================================
# AGENT 1: SYMPTOM ANALYSIS
# =====================================

def symptom_analysis_node(state: HealthGraphState):
    from app.agents.symptom_agent import analyze_symptom_patterns

    assessments = state.get("assessments", [])

    if not assessments:
        return {
            "symptom_analysis": {
                "message": "No assessment history available."
            }
        }

    return {
        "symptom_analysis": analyze_symptom_patterns(assessments)
    }


# =====================================
# AGENT 2: LIFE-STAGE ANALYSIS
# =====================================

def life_stage_node(state: HealthGraphState):
    from app.agents.life_stage_agent import analyze_life_stage

    assessment = state.get("assessment")

    if assessment is None:
        return {
            "life_stage_analysis": {
                "message": "No health assessment available."
            }
        }

    return {
        "life_stage_analysis": analyze_life_stage(assessment)
    }


# =====================================
# AGENT 3: WELLNESS RECOMMENDATIONS
# =====================================

def wellness_node(state: HealthGraphState):
    from app.agents.wellness_agent import (
        generate_wellness_recommendations
    )

    assessment = state.get("assessment")

    if assessment is None:
        return {
            "wellness_recommendations": {
                "message": "No health assessment available."
            }
        }

    return {
        "wellness_recommendations": (
            generate_wellness_recommendations(assessment)
        )
    }


# =====================================
# AGENT 4: HEALTH TREND ANALYSIS
# =====================================

def health_trend_node(state: HealthGraphState):
    from app.agents.trend_agent import analyze_health_trends

    assessments = state.get("assessments", [])

    if not assessments:
        return {
            "health_trends": {
                "message": "No assessment history available."
            }
        }

    return {
        "health_trends": analyze_health_trends(assessments)
    }


# =====================================
# AGENT 5: WOMEN'S HEALTH ASSISTANT
# =====================================

def health_assistant_node(state: HealthGraphState):
    from app.agents.health_assistant import answer_health_question

    agent_insights = {
        "symptom_analysis": state.get("symptom_analysis"),
        "life_stage_analysis": state.get("life_stage_analysis"),
        "wellness_recommendations": state.get(
            "wellness_recommendations"
        ),
        "health_trends": state.get("health_trends"),
    }

    response = answer_health_question(
        question=state["question"],
        assessment=state.get("assessment"),
        agent_insights=agent_insights,
    )

    return {
        "assistant_response": response
    }


# =====================================
# BUILD LANGGRAPH WORKFLOW
# =====================================

def build_health_graph():

    graph = StateGraph(HealthGraphState)

    graph.add_node("medical_safety", medical_safety_node)
    graph.add_node("symptom_analysis", symptom_analysis_node)
    graph.add_node("life_stage", life_stage_node)
    graph.add_node("wellness", wellness_node)
    graph.add_node("health_trends", health_trend_node)
    graph.add_node("health_assistant", health_assistant_node)

    # Safety runs first
    graph.add_edge(START, "medical_safety")

    # Route based on safety result
    graph.add_conditional_edges(
        "medical_safety",
        route_after_safety,
        {
            "stop": END,
            "continue": "symptom_analysis",
        },
    )

    # Remaining agent sequence
    graph.add_edge("symptom_analysis", "life_stage")
    graph.add_edge("life_stage", "wellness")
    graph.add_edge("wellness", "health_trends")
    graph.add_edge("health_trends", "health_assistant")
    graph.add_edge("health_assistant", END)

    return graph.compile()


# =====================================
# CREATE GRAPH INSTANCE
# =====================================

health_graph = build_health_graph()
