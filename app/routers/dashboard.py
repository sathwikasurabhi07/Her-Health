
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import HealthAssessment, User
from app.schemas import DashboardBMITrendItem, DashboardResponse


router = APIRouter(
    prefix="/api/dashboard",
    tags=["dashboard"],
)


@router.get(
    "",
    response_model=DashboardResponse,
    status_code=status.HTTP_200_OK,
)
def get_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessments = (
        db.query(HealthAssessment)
        .filter(HealthAssessment.user_id == current_user.id)
        .order_by(HealthAssessment.created_at.desc())
        .all()
    )

    # Collect all health modules used by this user.
    available_modules = []

    for assessment in assessments:
        for module in assessment.health_modules or []:
            if module not in available_modules:
                available_modules.append(module)

    # Calculate BMI history.
    bmi_trend = []

    for assessment in reversed(assessments):
        bmi = None

        if (
            assessment.height_cm
            and assessment.height_cm > 0
            and assessment.weight_kg
            and assessment.weight_kg > 0
        ):
            height_m = assessment.height_cm / 100
            bmi = round(
                assessment.weight_kg / (height_m ** 2),
                2,
            )

        bmi_trend.append(
            DashboardBMITrendItem(
                assessment_id=assessment.id,
                bmi=bmi,
                created_at=assessment.created_at,
            )
        )

    latest_assessment = assessments[0] if assessments else None

    return DashboardResponse(
        total_assessments=len(assessments),
        latest_assessment=latest_assessment,
        available_modules=available_modules,
        latest_assessment_date=(
            latest_assessment.created_at
            if latest_assessment else None
        ),
        current_life_stage=(
            latest_assessment.life_stage
            if latest_assessment else None
        ),
        bmi_trend=bmi_trend,
    )
