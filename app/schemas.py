
from typing import Literal
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# =====================================
# AUTHENTICATION SCHEMAS
# =====================================

class UserRegister(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: EmailStr
    is_active: bool


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# =====================================
# HEALTH MODULES
# =====================================

HealthModule = Literal[
    "menstrual",
    "pregnancy",
    "postpartum",
    "post_abortion",
    "pcos",
    "menopause",
]


# =====================================
# CREATE HEALTH ASSESSMENT
# =====================================

class HealthAssessmentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # Selected health modules
    health_modules: list[HealthModule] = Field(
        min_length=1,
        max_length=6,
    )

    # Basic health information
    age: int = Field(ge=18, le=100)
    height_cm: float = Field(ge=100, le=250)
    weight_kg: float = Field(ge=25, le=300)

    # Life stage
    life_stage: Literal[
        "young_adult",
        "reproductive",
        "pregnancy",
        "postpartum",
        "perimenopause",
        "menopause",
        "postmenopause",
    ]

    # Lifestyle
    activity_level: Literal[
        "sedentary",
        "light",
        "moderate",
        "active",
        "very_active",
    ]

    sleep_hours: float = Field(ge=0, le=16)
    stress_level: int = Field(ge=1, le=10)

    dietary_preference: Literal[
        "vegetarian",
        "vegan",
        "non_vegetarian",
        "eggetarian",
        "other",
    ]

    # General symptoms
    symptoms: list[str] = Field(
        default_factory=list,
        max_length=30,
    )

    # =================================
    # MENSTRUAL HEALTH
    # =================================

    cycle_length_days: int | None = Field(
        default=None,
        ge=15,
        le=60,
    )

    period_duration_days: int | None = Field(
        default=None,
        ge=1,
        le=15,
    )

    menstrual_symptoms: list[str] = Field(
        default_factory=list,
        max_length=20,
    )

    last_period_start_date: date | None = None

    cycle_phase: Literal[
        "menstrual",
        "follicular",
        "ovulation",
        "luteal",
    ] | None = None

    period_flow: Literal[
        "light",
        "moderate",
        "heavy",
    ] | None = None

    cycle_regularity: Literal[
        "regular",
        "irregular",
        "unknown",
    ] = "unknown"

    pms_symptoms: list[str] = Field(
        default_factory=list,
        max_length=20,
    )

    # =================================
    # PREGNANCY
    # =================================

    pregnancy_week: int | None = Field(
        default=None,
        ge=1,
        le=42,
    )

    expected_due_date: date | None = None

    pregnancy_symptoms: list[str] = Field(
        default_factory=list,
        max_length=30,
    )

    prenatal_care_status: Literal[
        "started",
        "not_started",
        "not_sure",
    ] | None = None

    pregnancy_notes: str | None = Field(
        default=None,
        max_length=1000,
    )

    # =================================
    # POSTPARTUM
    # =================================

    delivery_date: date | None = None

    delivery_type: Literal[
        "vaginal",
        "c_section",
        "assisted",
        "prefer_not_to_say",
    ] | None = None

    feeding_method: Literal[
        "breastfeeding",
        "formula",
        "mixed",
        "not_applicable",
        "prefer_not_to_say",
    ] | None = None

    postpartum_symptoms: list[str] = Field(
        default_factory=list,
        max_length=30,
    )

    emotional_wellbeing: int | None = Field(
        default=None,
        ge=1,
        le=10,
    )

    postpartum_care_status: Literal[
        "started",
        "not_started",
        "not_sure",
        "completed",
    ] | None = None

    # =================================
    # ABORTION / POST-ABORTION
    # =================================

    abortion_date: date | None = None

    abortion_type: Literal[
        "medical",
        "procedural",
        "prefer_not_to_say",
    ] | None = None

    post_abortion_symptoms: list[str] = Field(
        default_factory=list,
        max_length=30,
    )

    recovery_status: Literal[
        "recovering",
        "recovered",
        "needs_follow_up",
        "not_sure",
    ] | None = None

    post_abortion_care_status: Literal[
        "completed",
        "scheduled",
        "not_scheduled",
        "not_sure",
    ] | None = None

    post_abortion_notes: str | None = Field(
        default=None,
        max_length=1000,
    )

    # =================================
    # PCOS / PCOD
    # =================================

    pcos_diagnosis_status: Literal[
        "diagnosed",
        "suspected",
        "not_diagnosed",
        "unsure",
    ] | None = None

    pcos_symptoms: list[str] = Field(
        default_factory=list,
        max_length=30,
    )

    pcos_symptom_duration_months: int | None = Field(
        default=None,
        ge=0,
        le=600,
    )

    pcos_treatment_status: Literal[
        "none",
        "lifestyle",
        "medication",
        "combined",
        "not_sure",
    ] | None = None

    pcos_medication_notes: str | None = Field(
        default=None,
        max_length=1000,
    )

    pcos_last_checkup_date: date | None = None

    pcos_notes: str | None = Field(
        default=None,
        max_length=1000,
    )

    # =================================
    # MENOPAUSE / PERIMENOPAUSE
    # =================================

    menopause_stage: Literal[
        "perimenopause",
        "menopause",
        "postmenopause",
    ] | None = None

    menopause_symptoms: list[str] = Field(
        default_factory=list,
        max_length=30,
    )

    menopause_symptom_duration_months: int | None = Field(
        default=None,
        ge=0,
        le=600,
    )

    menopause_treatment_status: str | None = Field(
        default=None,
        max_length=100,
    )

    menopause_medication_notes: str | None = Field(
        default=None,
        max_length=1000,
    )

    menopause_last_checkup_date: date | None = None

    menopause_notes: str | None = Field(
        default=None,
        max_length=2000,
    )


# =====================================
# HEALTH ASSESSMENT RESPONSE
# =====================================

class HealthAssessmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    health_modules: list[str]

    # Basic health information
    age: int
    height_cm: float
    weight_kg: float
    life_stage: str
    activity_level: str
    sleep_hours: float
    stress_level: int
    dietary_preference: str
    symptoms: list[str]

    # Menstrual health
    cycle_length_days: int | None
    period_duration_days: int | None
    menstrual_symptoms: list[str]
    last_period_start_date: date | None
    cycle_phase: str | None
    period_flow: str | None
    cycle_regularity: str | None
    pms_symptoms: list[str]

    # Pregnancy
    pregnancy_week: int | None
    expected_due_date: date | None
    pregnancy_symptoms: list[str]
    prenatal_care_status: str | None
    pregnancy_notes: str | None

    # Postpartum
    delivery_date: date | None
    delivery_type: str | None
    feeding_method: str | None
    postpartum_symptoms: list[str]
    emotional_wellbeing: int | None
    postpartum_care_status: str | None

    # Post-abortion
    abortion_date: date | None
    abortion_type: str | None
    post_abortion_symptoms: list[str]
    recovery_status: str | None
    post_abortion_care_status: str | None
    post_abortion_notes: str | None

    # PCOS / PCOD
    pcos_diagnosis_status: str | None
    pcos_symptoms: list[str]
    pcos_symptom_duration_months: int | None
    pcos_treatment_status: str | None
    pcos_medication_notes: str | None
    pcos_last_checkup_date: date | None
    pcos_notes: str | None

    # Menopause
    menopause_stage: str | None
    menopause_symptoms: list[str]
    menopause_symptom_duration_months: int | None
    menopause_treatment_status: str | None
    menopause_medication_notes: str | None
    menopause_last_checkup_date: date | None
    menopause_notes: str | None


# =====================================
# PHASE 5: PERSONALIZED HEALTH RESULTS
# =====================================

class HealthRecommendation(BaseModel):
    category: Literal[
        "lifestyle",
        "nutrition",
        "tracking",
        "professional_care",
    ]

    title: str
    description: str

    priority: Literal[
        "general",
        "follow_up",
    ] = "general"


class ModuleAnalysisResult(BaseModel):
    module: HealthModule

    status: Literal[
        "reviewed",
        "insufficient_information",
    ]

    summary: str

    observations: list[str] = Field(
        default_factory=list,
        max_length=20,
    )

    recommendations: list[HealthRecommendation] = Field(
        default_factory=list,
        max_length=20,
    )

    safety_messages: list[str] = Field(
        default_factory=list,
        max_length=10,
    )


class HealthAssessmentResult(BaseModel):
    assessment_id: int

    overall_summary: str

    module_results: list[ModuleAnalysisResult] = Field(
        default_factory=list,
        max_length=6,
    )

    general_recommendations: list[HealthRecommendation] = Field(
        default_factory=list,
        max_length=20,
    )

    safety_messages: list[str] = Field(
        default_factory=list,
        max_length=10,
    )

    medical_disclaimer: str = (
        "HerHealth provides general health and wellness information. "
        "It does not diagnose medical conditions or replace professional "
        "medical advice."
    )

    generated_at: datetime


# =====================================
# PHASE 7: DASHBOARD SCHEMAS
# =====================================

class DashboardBMITrendItem(BaseModel):
    assessment_id: int
    bmi: float | None = None
    created_at: datetime


class DashboardResponse(BaseModel):
    total_assessments: int

    latest_assessment: HealthAssessmentResponse | None = None

    available_modules: list[HealthModule] = Field(
        default_factory=list,
    )

    latest_assessment_date: datetime | None = None

    bmi_trend: list[DashboardBMITrendItem] = Field(
        default_factory=list,
    )

    current_life_stage: str | None = None


# =====================================
# AI ASSISTANT CHAT SCHEMA
# =====================================

class HealthAssistantRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="User's women's health question",
    )
