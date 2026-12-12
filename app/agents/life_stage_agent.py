
def analyze_life_stage(assessment):
    """
    Identify the user's life stage and collect relevant
    health information from the latest assessment.

    This function does not diagnose medical conditions.
    """

    if assessment is None:
        return {
            "message": "No assessment available.",
            "life_stage": None,
            "active_modules": [],
            "stage_details": {}
        }

    life_stage = assessment.life_stage

    active_modules = assessment.health_modules or []

    stage_details = {}

    # Menstrual health
    if "menstrual" in active_modules:
        stage_details["menstrual"] = {
            "cycle_length_days": assessment.cycle_length_days,
            "period_duration_days": assessment.period_duration_days,
            "cycle_regularity": assessment.cycle_regularity,
            "cycle_phase": assessment.cycle_phase,
            "symptoms": assessment.menstrual_symptoms or [],
            "pms_symptoms": assessment.pms_symptoms or []
        }

    # Pregnancy
    if "pregnancy" in active_modules:
        stage_details["pregnancy"] = {
            "pregnancy_week": assessment.pregnancy_week,
            "expected_due_date": assessment.expected_due_date,
            "symptoms": assessment.pregnancy_symptoms or [],
            "prenatal_care_status": assessment.prenatal_care_status
        }

    # Postpartum
    if "postpartum" in active_modules:
        stage_details["postpartum"] = {
            "delivery_date": assessment.delivery_date,
            "delivery_type": assessment.delivery_type,
            "feeding_method": assessment.feeding_method,
            "symptoms": assessment.postpartum_symptoms or [],
            "emotional_wellbeing": assessment.emotional_wellbeing
        }

    # Post-abortion wellness
    if "post_abortion" in active_modules:
        stage_details["post_abortion"] = {
            "abortion_date": assessment.abortion_date,
            "abortion_type": assessment.abortion_type,
            "symptoms": assessment.post_abortion_symptoms or [],
            "recovery_status": assessment.recovery_status,
            "care_status": assessment.post_abortion_care_status
        }

    # PCOS / PCOD
    if "pcos" in active_modules:
        stage_details["pcos"] = {
            "diagnosis_status": assessment.pcos_diagnosis_status,
            "symptoms": assessment.pcos_symptoms or [],
            "symptom_duration_months": assessment.pcos_symptom_duration_months,
            "treatment_status": assessment.pcos_treatment_status
        }

    # Menopause and perimenopause
    if "menopause" in active_modules:
        stage_details["menopause"] = {
            "menopause_stage": assessment.menopause_stage,
            "symptoms": assessment.menopause_symptoms or [],
            "symptom_duration_months": assessment.menopause_symptom_duration_months,
            "treatment_status": assessment.menopause_treatment_status
        }

    return {
        "message": "Life-stage analysis completed.",
        "life_stage": life_stage,
        "active_modules": active_modules,
        "stage_details": stage_details
    }
