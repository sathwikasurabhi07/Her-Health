from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import Assessment, User

router = APIRouter(
    prefix="/api/results",
    tags=["wellness results"],
)


def get_bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal range"
    elif bmi < 30:
        return "Overweight range"
    return "Obesity range"


def generate_wellness_tips(assessment: Assessment) -> list[str]:
    tips = []

    if assessment.sleep_hours < 7:
        tips.append(
            "Consider building a consistent sleep routine. "
            "Most adults need around 7–9 hours of sleep."
        )
    else:
        tips.append(
            "Keep maintaining a consistent sleep schedule."
        )

    if assessment.water_intake_liters < 2:
        tips.append(
            "Review your hydration throughout the day. "
            "Fluid needs vary with activity, climate, and health."
        )
    else:
        tips.append(
            "Continue paying attention to hydration and thirst."
        )

    if assessment.activity_level in ["Sedentary", "Lightly active"]:
        tips.append(
            "If suitable for you, gradually add comfortable "
            "movement to your daily routine."
        )
    else:
        tips.append(
            "Balance physical activity with recovery and rest."
        )

    tips.append(
        "Aim for balanced meals, regular checkups, "
        "and habits that feel sustainable."
    )

    return tips


@router.get("/{assessment_id}")
def get_wellness_results(
    assessment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessment = (
        db.query(Assessment)
        .filter(
            Assessment.id == assessment_id,
            Assessment.user_id == current_user.id,
        )
        .first()
    )

    if assessment is None:
        raise HTTPException(
            status_code=404,
            detail="Assessment not found.",
        )

    return {
        "assessment_id": assessment.id,
        "bmi": assessment.bmi,
        "bmi_category": get_bmi_category(assessment.bmi),
        "wellness_tips": generate_wellness_tips(assessment),
        "disclaimer": (
            "These are general wellness suggestions, "
            "not a medical diagnosis or personalized medical advice."
        ),
    }