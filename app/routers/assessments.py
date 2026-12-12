
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import HealthAssessment, User

from app.schemas import (
    HealthAssessmentCreate,
    HealthAssessmentResponse,
    HealthAssessmentResult,
    HealthAssistantRequest,
)

from app.services.health_analysis import analyze_health_assessment

from app.agents.symptom_agent import analyze_symptom_patterns
from app.agents.life_stage_agent import analyze_life_stage
from app.agents.wellness_agent import generate_wellness_recommendations
from app.agents.trend_agent import analyze_health_trends
from app.agents.health_assistant import answer_health_question
from app.agents.health_graph import health_graph


# =====================================
# ROUTER CONFIGURATION
# =====================================

router = APIRouter(
    prefix="/api/assessments",
    tags=["health assessments"],
)


# =====================================
# HELPER: GET USER ASSESSMENT
# =====================================

def get_user_assessment(
    assessment_id: int,
    db: Session,
    current_user: User,
):
    assessment = (
        db.query(HealthAssessment)
        .filter(
            HealthAssessment.id == assessment_id,
            HealthAssessment.user_id == current_user.id,
        )
        .first()
    )

    if assessment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Health assessment not found.",
        )

    return assessment


# =====================================
# PHASE 4: CREATE HEALTH ASSESSMENT
# =====================================

@router.post(
    "/",
    response_model=HealthAssessmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_health_assessment(
    assessment_data: HealthAssessmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessment = HealthAssessment(
        **assessment_data.model_dump(),
        user_id=current_user.id,
    )

    db.add(assessment)
    db.commit()
    db.refresh(assessment)

    return assessment


# =====================================
# PHASE 5: PERSONALIZED HEALTH RESULTS
# =====================================

@router.get(
    "/{assessment_id}/results",
    response_model=HealthAssessmentResult,
)
def get_health_assessment_results(
    assessment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessment = get_user_assessment(
        assessment_id,
        db,
        current_user,
    )

    result = analyze_health_assessment(assessment)

    return result


# =====================================
# PHASE 6: ASSESSMENT HISTORY
# =====================================

@router.get(
    "/",
    response_model=list[HealthAssessmentResponse],
)
def get_assessment_history(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessments = (
        db.query(HealthAssessment)
        .filter(
            HealthAssessment.user_id == current_user.id
        )
        .order_by(HealthAssessment.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    return assessments


# =====================================
# AGENT 1: SYMPTOM PATTERN ANALYSIS
# =====================================

@router.get("/patterns")
def get_symptom_patterns(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessments = (
        db.query(HealthAssessment)
        .filter(
            HealthAssessment.user_id == current_user.id
        )
        .order_by(HealthAssessment.created_at.desc())
        .all()
    )

    if not assessments:
        return {
            "message": "No assessment history available.",
            "recurring_symptoms": [],
            "new_symptoms": [],
            "total_assessments_analyzed": 0,
        }

    return analyze_symptom_patterns(assessments)


# =====================================
# AGENT 2: LIFE-STAGE ANALYSIS
# =====================================

@router.get("/life-stage")
def get_life_stage_analysis(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessment = (
        db.query(HealthAssessment)
        .filter(
            HealthAssessment.user_id == current_user.id
        )
        .order_by(HealthAssessment.created_at.desc())
        .first()
    )

    if assessment is None:
        return {
            "message": "No health assessment available."
        }

    return analyze_life_stage(assessment)


# =====================================
# AGENT 3: PERSONALIZED WELLNESS
# =====================================

@router.get("/wellness-recommendations")
def get_wellness_recommendations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessment = (
        db.query(HealthAssessment)
        .filter(
            HealthAssessment.user_id == current_user.id
        )
        .order_by(HealthAssessment.created_at.desc())
        .first()
    )

    if assessment is None:
        return {
            "message": "No health assessment available.",
            "recommendations": [],
        }

    return generate_wellness_recommendations(assessment)


# =====================================
# AGENT 4: HEALTH TREND ANALYSIS
# =====================================

@router.get("/trends")
def get_health_trends(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessments = (
        db.query(HealthAssessment)
        .filter(
            HealthAssessment.user_id == current_user.id
        )
        .order_by(HealthAssessment.created_at.desc())
        .all()
    )

    if not assessments:
        return {
            "message": "No assessment history available.",
            "total_assessments_analyzed": 0,
            "trends": {},
        }

    return analyze_health_trends(assessments)


# =====================================
# AGENT 5: WOMEN'S HEALTH ASSISTANT
# =====================================

@router.post("/assistant/chat")
def health_assistant_chat(
    chat_data: HealthAssistantRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessment = (
        db.query(HealthAssessment)
        .filter(
            HealthAssessment.user_id == current_user.id
        )
        .order_by(HealthAssessment.created_at.desc())
        .first()
    )

    response = answer_health_question(
        question=chat_data.question,
        assessment=assessment,
    )

    return response


# =====================================
# LANGGRAPH: COMPLETE HERHEALTH WORKFLOW
# =====================================

@router.post(
    "/assistant/graph",
    status_code=status.HTTP_200_OK,
)
def run_health_graph(
    chat_data: HealthAssistantRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessments = (
        db.query(HealthAssessment)
        .filter(
            HealthAssessment.user_id == current_user.id
        )
        .order_by(HealthAssessment.created_at.desc())
        .all()
    )

    latest_assessment = (
        assessments[0] if assessments else None
    )

    initial_state = {
        "question": chat_data.question,
        "assessment": latest_assessment,
        "assessments": assessments,
        "safety_check": None,
        "symptom_analysis": None,
        "life_stage_analysis": None,
        "wellness_recommendations": None,
        "health_trends": None,
        "assistant_response": None,
    }

    result = health_graph.invoke(initial_state)

    return {
        "message": "HerHealth multi-agent workflow completed.",
        "results": {
            "safety_check": result.get("safety_check"),
            "symptom_analysis": result.get("symptom_analysis"),
            "life_stage_analysis": result.get(
                "life_stage_analysis"
            ),
            "wellness_recommendations": result.get(
                "wellness_recommendations"
            ),
            "health_trends": result.get("health_trends"),
            "assistant_response": result.get(
                "assistant_response"
            ),
        },
    }


# =====================================
# GET SINGLE ASSESSMENT
# IMPORTANT: KEEP THIS ROUTE LAST
# =====================================

@router.get(
    "/{assessment_id}",
    response_model=HealthAssessmentResponse,
)
def get_single_assessment(
    assessment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessment = get_user_assessment(
        assessment_id,
        db,
        current_user,
    )

    return assessment
