
from datetime import datetime
from typing import Optional

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


# =====================================
# USER MODEL
# =====================================

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )

    full_name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255), unique=True, index=True, nullable=False
    )

    hashed_password: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    assessments: Mapped[list["HealthAssessment"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )


# =====================================
# HEALTH ASSESSMENT MODEL
# =====================================

class HealthAssessment(Base):
    __tablename__ = "health_assessments"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False, index=True
    )

    # General information
    health_modules: Mapped[list] = mapped_column(JSON, nullable=False)

    age: Mapped[int] = mapped_column(Integer, nullable=False)
    height_cm: Mapped[float] = mapped_column(Float, nullable=False)
    weight_kg: Mapped[float] = mapped_column(Float, nullable=False)

    life_stage: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    activity_level: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    sleep_hours: Mapped[float] = mapped_column(Float, nullable=False)
    stress_level: Mapped[int] = mapped_column(Integer, nullable=False)

    dietary_preference: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    symptoms: Mapped[list] = mapped_column(
        JSON, nullable=False, default=list
    )

    # =====================================
    # MENSTRUAL MODULE
    # =====================================

    cycle_length_days: Mapped[Optional[int]] = mapped_column(
        Integer, nullable=True
    )

    period_duration_days: Mapped[Optional[int]] = mapped_column(
        Integer, nullable=True
    )

    menstrual_symptoms: Mapped[list] = mapped_column(
        JSON, nullable=False, default=list
    )

    last_period_start_date: Mapped[Optional[datetime]] = mapped_column(
        Date, nullable=True
    )

    cycle_phase: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    period_flow: Mapped[Optional[str]] = mapped_column(
        String(20), nullable=True
    )

    cycle_regularity: Mapped[Optional[str]] = mapped_column(
        String(20), nullable=True
    )

    pms_symptoms: Mapped[list] = mapped_column(
        JSON, nullable=False, default=list
    )

    # =====================================
    # PREGNANCY MODULE
    # =====================================

    pregnancy_week: Mapped[Optional[int]] = mapped_column(
        Integer, nullable=True
    )

    expected_due_date: Mapped[Optional[datetime]] = mapped_column(
        Date, nullable=True
    )

    pregnancy_symptoms: Mapped[list] = mapped_column(
        JSON, nullable=False, default=list
    )

    prenatal_care_status: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    pregnancy_notes: Mapped[Optional[str]] = mapped_column(
        Text, nullable=True
    )

    # =====================================
    # POSTPARTUM MODULE
    # =====================================

    delivery_date: Mapped[Optional[datetime]] = mapped_column(
        Date, nullable=True
    )

    delivery_type: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    feeding_method: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    postpartum_symptoms: Mapped[list] = mapped_column(
        JSON, nullable=False, default=list
    )

    emotional_wellbeing: Mapped[Optional[int]] = mapped_column(
        Integer, nullable=True
    )

    postpartum_care_status: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    # =====================================
    # POST-ABORTION MODULE
    # =====================================

    abortion_date: Mapped[Optional[datetime]] = mapped_column(
        Date, nullable=True
    )

    abortion_type: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    post_abortion_symptoms: Mapped[list] = mapped_column(
        JSON, nullable=False, default=list
    )

    recovery_status: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    post_abortion_care_status: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    post_abortion_notes: Mapped[Optional[str]] = mapped_column(
        Text, nullable=True
    )

    # =====================================
    # PCOS / PCOD MODULE
    # =====================================

    pcos_diagnosis_status: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    pcos_symptoms: Mapped[list] = mapped_column(
        JSON, nullable=False, default=list
    )

    pcos_symptom_duration_months: Mapped[Optional[int]] = mapped_column(
        Integer, nullable=True
    )

    pcos_treatment_status: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )

    pcos_medication_notes: Mapped[Optional[str]] = mapped_column(
        Text, nullable=True
    )

    pcos_last_checkup_date: Mapped[Optional[datetime]] = mapped_column(
        Date, nullable=True
    )

    pcos_notes: Mapped[Optional[str]] = mapped_column(
        Text, nullable=True
    )

    # =====================================
    # MENOPAUSE MODULE
    # =====================================

    menopause_stage: Mapped[Optional[str]] = mapped_column(
        Text, nullable=True
    )

    menopause_symptoms: Mapped[list] = mapped_column(
        JSON, nullable=False, default=list
    )

    menopause_symptom_duration_months: Mapped[Optional[int]] = mapped_column(
        Integer, nullable=True
    )

    menopause_treatment_status: Mapped[Optional[str]] = mapped_column(
        String(100), nullable=True
    )

    menopause_medication_notes: Mapped[Optional[str]] = mapped_column(
        Text, nullable=True
    )

    menopause_last_checkup_date: Mapped[Optional[datetime]] = mapped_column(
        Date, nullable=True
    )

    menopause_notes: Mapped[Optional[str]] = mapped_column(
        Text, nullable=True
    )

    # =====================================
    # TIMESTAMP AND RELATIONSHIP
    # =====================================

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    user: Mapped["User"] = relationship(
        back_populates="assessments"
    )
