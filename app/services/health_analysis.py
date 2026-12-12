
from datetime import date

from app.models import HealthAssessment
from app.schemas import (
    HealthAssessmentResult,
    HealthRecommendation,
    ModuleAnalysisResult,
)


MEDICAL_DISCLAIMER = (
    "HerHealth provides general health and wellness information. "
    "It does not diagnose medical conditions or replace professional "
    "medical advice."
)


# =====================================
# RECOMMENDATION HELPER
# =====================================

def make_recommendation(
    category: str,
    title: str,
    description: str,
    priority: str = "general",
) -> HealthRecommendation:
    return HealthRecommendation(
        category=category,
        title=title,
        description=description,
        priority=priority,
    )


# =====================================
# SAFETY CHECKS
# =====================================

def check_urgent_symptoms(assessment: HealthAssessment) -> list[str]:
    """Identify reported symptoms that may need medical attention."""

    messages = []

    symptom_groups = [
        assessment.symptoms or [],
        assessment.menstrual_symptoms or [],
        assessment.pregnancy_symptoms or [],
        assessment.postpartum_symptoms or [],
        assessment.post_abortion_symptoms or [],
        assessment.pcos_symptoms or [],
        assessment.menopause_symptoms or [],
    ]

    all_symptoms = " ".join(
        str(item).lower()
        for group in symptom_groups
        for item in group
    )

    urgent_keywords = {
        "heavy bleeding": "Heavy bleeding",
        "severe bleeding": "Severe bleeding",
        "fainting": "Fainting",
        "chest pain": "Chest pain",
        "difficulty breathing": "Difficulty breathing",
        "shortness of breath": "Shortness of breath",
        "severe abdominal pain": "Severe abdominal pain",
        "suicidal thoughts": "Suicidal thoughts",
    }

    for keyword, label in urgent_keywords.items():
        if keyword in all_symptoms:
            messages.append(
                f"You reported {label.lower()}. Please seek urgent "
                "medical assessment. If symptoms are severe or "
                "life-threatening, contact local emergency services."
            )

    if (
        assessment.health_modules
        and "pregnancy" in assessment.health_modules
    ):
        if "severe headache" in all_symptoms or "vision changes" in all_symptoms:
            messages.append(
                "Severe headache or vision changes during pregnancy "
                "need urgent medical assessment."
            )

    if assessment.health_modules:
        recovery_modules = {"postpartum", "post_abortion"}

        if recovery_modules.intersection(assessment.health_modules):
            if "fever" in all_symptoms:
                messages.append(
                    "Fever during postpartum or post-abortion recovery "
                    "needs prompt medical assessment."
                )

    # Bleeding after menopause should always be medically evaluated.
    if (
        assessment.health_modules
        and "menopause" in assessment.health_modules
        and assessment.menopause_stage in {"menopause", "postmenopause"}
        and "bleeding" in all_symptoms
    ):
        messages.append(
            "You reported bleeding during the menopause or "
            "postmenopause stage. Any bleeding after menopause should "
            "be evaluated promptly by a qualified healthcare professional."
        )

    return messages


# =====================================
# MENSTRUAL HEALTH ANALYSIS
# =====================================

def analyze_menstrual(
    assessment: HealthAssessment,
) -> ModuleAnalysisResult:

    observations = []
    recommendations = []

    if assessment.cycle_length_days is not None:
        observations.append(
            f"Your reported cycle length is "
            f"{assessment.cycle_length_days} days."
        )

    if assessment.period_duration_days is not None:
        observations.append(
            f"Your reported period duration is "
            f"{assessment.period_duration_days} days."
        )

    if assessment.cycle_regularity:
        observations.append(
            f"Your reported cycle regularity is "
            f"{assessment.cycle_regularity}."
        )

    if assessment.last_period_start_date:
        observations.append(
            f"Your last reported period started on "
            f"{assessment.last_period_start_date}."
        )

    recommendations.append(
        make_recommendation(
            "tracking",
            "Track your menstrual cycle",
            "Record period dates, flow, symptoms and cycle changes "
            "to help identify patterns over time.",
        )
    )

    recommendations.append(
        make_recommendation(
            "lifestyle",
            "Support menstrual wellbeing",
            "Maintain regular meals, hydration, sleep and gentle physical "
            "activity according to your comfort.",
        )
    )

    if not observations:
        return ModuleAnalysisResult(
            module="menstrual",
            status="insufficient_information",
            summary="More menstrual health information is needed for a useful review.",
            recommendations=recommendations,
        )

    return ModuleAnalysisResult(
        module="menstrual",
        status="reviewed",
        summary="Your menstrual information has been reviewed.",
        observations=observations,
        recommendations=recommendations,
    )


# =====================================
# PREGNANCY ANALYSIS
# =====================================

def analyze_pregnancy(
    assessment: HealthAssessment,
) -> ModuleAnalysisResult:

    observations = []
    recommendations = []

    if assessment.pregnancy_week is not None:
        observations.append(
            f"You reported being in pregnancy week "
            f"{assessment.pregnancy_week}."
        )

    if assessment.expected_due_date:
        observations.append(
            f"Your reported expected due date is "
            f"{assessment.expected_due_date}."
        )

    if assessment.prenatal_care_status:
        observations.append(
            f"Your reported prenatal care status is "
            f"{assessment.prenatal_care_status}."
        )

    recommendations.append(
        make_recommendation(
            "professional_care",
            "Continue prenatal care",
            "Attend appointments with your qualified healthcare professional "
            "and discuss any new or concerning symptoms.",
        )
    )

    recommendations.append(
        make_recommendation(
            "lifestyle",
            "Support your wellbeing",
            "Prioritize rest, hydration and balanced meals. Follow "
            "pregnancy-specific advice from your healthcare professional.",
        )
    )

    if not observations:
        return ModuleAnalysisResult(
            module="pregnancy",
            status="insufficient_information",
            summary="More pregnancy information is needed for a useful review.",
            recommendations=recommendations,
        )

    return ModuleAnalysisResult(
        module="pregnancy",
        status="reviewed",
        summary="Your pregnancy information has been reviewed.",
        observations=observations,
        recommendations=recommendations,
    )


# =====================================
# POSTPARTUM ANALYSIS
# =====================================

def analyze_postpartum(
    assessment: HealthAssessment,
) -> ModuleAnalysisResult:

    observations = []
    recommendations = []

    if assessment.delivery_date:
        observations.append(
            f"Your reported delivery date is {assessment.delivery_date}."
        )

    if assessment.delivery_type:
        observations.append(
            f"Your reported delivery type is {assessment.delivery_type}."
        )

    if assessment.feeding_method:
        observations.append(
            f"Your reported feeding method is {assessment.feeding_method}."
        )

    if assessment.emotional_wellbeing:
        observations.append(
            f"You reported your emotional wellbeing as "
            f"{assessment.emotional_wellbeing}."
        )

    recommendations.append(
        make_recommendation(
            "professional_care",
            "Attend postpartum follow-ups",
            "Discuss physical recovery, emotional wellbeing and any "
            "ongoing symptoms with your healthcare professional.",
        )
    )

    recommendations.append(
        make_recommendation(
            "lifestyle",
            "Make time for recovery",
            "Prioritize rest, nourishment, hydration and support from "
            "trusted people where possible.",
        )
    )

    if not observations:
        return ModuleAnalysisResult(
            module="postpartum",
            status="insufficient_information",
            summary="More postpartum information is needed for a useful review.",
            recommendations=recommendations,
        )

    return ModuleAnalysisResult(
        module="postpartum",
        status="reviewed",
        summary="Your postpartum information has been reviewed.",
        observations=observations,
        recommendations=recommendations,
    )


# =====================================
# POST-ABORTION ANALYSIS
# =====================================

def analyze_post_abortion(
    assessment: HealthAssessment,
) -> ModuleAnalysisResult:

    observations = []
    recommendations = []

    if assessment.abortion_date:
        observations.append(
            f"Your reported abortion date is {assessment.abortion_date}."
        )

    if assessment.abortion_type:
        observations.append(
            f"You reported the abortion type as {assessment.abortion_type}."
        )

    if assessment.recovery_status:
        observations.append(
            f"Your reported recovery status is {assessment.recovery_status}."
        )

    if assessment.post_abortion_care_status:
        observations.append(
            f"Your reported post-abortion care status is "
            f"{assessment.post_abortion_care_status}."
        )

    recommendations.append(
        make_recommendation(
            "professional_care",
            "Follow recovery guidance",
            "Follow the instructions provided by your healthcare professional "
            "and seek medical advice if symptoms persist or worsen.",
        )
    )

    recommendations.append(
        make_recommendation(
            "tracking",
            "Monitor recovery",
            "Keep track of bleeding, pain, fever and other changes during "
            "recovery so you can discuss them with a healthcare professional.",
        )
    )

    if not observations:
        return ModuleAnalysisResult(
            module="post_abortion",
            status="insufficient_information",
            summary="More recovery information is needed for a useful review.",
            recommendations=recommendations,
        )

    return ModuleAnalysisResult(
        module="post_abortion",
        status="reviewed",
        summary="Your post-abortion recovery information has been reviewed.",
        observations=observations,
        recommendations=recommendations,
    )


# =====================================
# PCOS / PCOD ANALYSIS
# =====================================

def analyze_pcos(
    assessment: HealthAssessment,
) -> ModuleAnalysisResult:

    observations = []
    recommendations = []

    if assessment.pcos_diagnosis_status:
        observations.append(
            f"Your reported PCOS diagnosis status is "
            f"{assessment.pcos_diagnosis_status}."
        )

    if assessment.pcos_symptom_duration_months is not None:
        observations.append(
            f"You reported symptoms lasting "
            f"{assessment.pcos_symptom_duration_months} months."
        )

    if assessment.pcos_treatment_status:
        observations.append(
            f"Your reported treatment status is "
            f"{assessment.pcos_treatment_status}."
        )

    if assessment.pcos_last_checkup_date:
        observations.append(
            f"Your reported last check-up date is "
            f"{assessment.pcos_last_checkup_date}."
        )

    recommendations.append(
        make_recommendation(
            "tracking",
            "Track symptom patterns",
            "Record changes in your menstrual cycle, skin, hair, mood "
            "and other symptoms to discuss during medical appointments.",
        )
    )

    recommendations.append(
        make_recommendation(
            "professional_care",
            "Review your care plan",
            "Discuss ongoing symptoms, treatment options and follow-up "
            "with a qualified healthcare professional.",
        )
    )

    if not observations:
        return ModuleAnalysisResult(
            module="pcos",
            status="insufficient_information",
            summary="More PCOS-related information is needed for a useful review.",
            recommendations=recommendations,
        )

    return ModuleAnalysisResult(
        module="pcos",
        status="reviewed",
        summary="Your PCOS-related information has been reviewed.",
        observations=observations,
        recommendations=recommendations,
    )


# =====================================
# MENOPAUSE / PERIMENOPAUSE ANALYSIS
# =====================================

def analyze_menopause(
    assessment: HealthAssessment,
) -> ModuleAnalysisResult:

    observations = []
    recommendations = []

    if assessment.menopause_stage:
        stage_names = {
            "perimenopause": "Perimenopause",
            "menopause": "Menopause",
            "postmenopause": "Postmenopause",
        }

        stage_label = stage_names.get(
            assessment.menopause_stage,
            assessment.menopause_stage,
        )

        observations.append(
            f"Your reported life stage is {stage_label}."
        )

    if assessment.menopause_symptoms:
        symptoms = ", ".join(assessment.menopause_symptoms)

        observations.append(
            f"Your reported menopause-related symptoms include: {symptoms}."
        )

    if assessment.menopause_symptom_duration_months is not None:
        observations.append(
            f"You reported experiencing symptoms for "
            f"{assessment.menopause_symptom_duration_months} months."
        )

    if assessment.menopause_treatment_status:
        observations.append(
            f"Your reported treatment status is "
            f"{assessment.menopause_treatment_status}."
        )

    if assessment.menopause_last_checkup_date:
        observations.append(
            f"Your reported last check-up date is "
            f"{assessment.menopause_last_checkup_date}."
        )

    if assessment.menopause_medication_notes:
        observations.append(
            "You provided medication or treatment notes for your "
            "healthcare professional to review."
        )

    if assessment.menopause_notes:
        observations.append(
            "Additional menopause-related notes were provided."
        )

    recommendations.append(
        make_recommendation(
            "tracking",
            "Track menopause-related symptoms",
            "Record symptoms, their frequency, severity and duration. "
            "Tracking changes over time can help you discuss patterns "
            "with a healthcare professional.",
        )
    )

    recommendations.append(
        make_recommendation(
            "lifestyle",
            "Support everyday wellbeing",
            "Maintain regular sleep routines, balanced nutrition, "
            "hydration and physical activity that feels comfortable "
            "for you.",
        )
    )

    recommendations.append(
        make_recommendation(
            "professional_care",
            "Discuss symptoms and treatment options",
            "A qualified healthcare professional can help review "
            "persistent symptoms and discuss appropriate support "
            "and treatment options. Do not start or change medication "
            "without professional guidance.",
        )
    )

    if assessment.menopause_stage in {"menopause", "postmenopause"}:
        recommendations.append(
            make_recommendation(
                "professional_care",
                "Discuss any bleeding after menopause",
                "Bleeding after menopause should be evaluated promptly "
                "by a qualified healthcare professional, even if it "
                "happens only once.",
                priority="high",
            )
        )

    if not observations:
        return ModuleAnalysisResult(
            module="menopause",
            status="insufficient_information",
            summary=(
                "More menopause-related information is needed for "
                "a useful review."
            ),
            recommendations=recommendations,
        )

    return ModuleAnalysisResult(
        module="menopause",
        status="reviewed",
        summary=(
            "Your menopause-related information has been reviewed. "
            "The observations are based on the information you reported "
            "and do not establish a medical diagnosis."
        ),
        observations=observations,
        recommendations=recommendations,
    )


# =====================================
# REGISTER ALL SIX MODULE ANALYZERS
# =====================================

MODULE_ANALYZERS = {
    "menstrual": analyze_menstrual,
    "pregnancy": analyze_pregnancy,
    "postpartum": analyze_postpartum,
    "post_abortion": analyze_post_abortion,
    "pcos": analyze_pcos,
    "menopause": analyze_menopause,
}


# =====================================
# COMPLETE HEALTH ASSESSMENT ANALYSIS
# =====================================

def analyze_health_assessment(
    assessment: HealthAssessment,
) -> HealthAssessmentResult:
    """Generate a cautious, rule-based personalized wellness review."""

    selected_modules = assessment.health_modules or []

    module_results = []

    for module in selected_modules:
        analyzer = MODULE_ANALYZERS.get(module)

        if analyzer:
            module_results.append(analyzer(assessment))

    general_recommendations = [
        make_recommendation(
            "nutrition",
            "Maintain balanced nutrition",
            "Choose varied, nourishing foods and maintain hydration "
            "according to your individual needs.",
        ),
        make_recommendation(
            "lifestyle",
            "Support healthy routines",
            "Aim for consistent sleep, manageable activity and stress "
            "management that suit your circumstances.",
        ),
    ]

    safety_messages = check_urgent_symptoms(assessment)

    if safety_messages:
        overall_summary = (
            "Your assessment was reviewed. Some reported symptoms may "
            "need urgent medical attention. Please read the safety messages."
        )
    elif not module_results:
        overall_summary = (
            "No health modules were selected for this assessment."
        )
    else:
        overall_summary = (
            "Your selected health modules have been reviewed. "
            "The observations and recommendations below are general "
            "wellness guidance, not a medical diagnosis."
        )

    return HealthAssessmentResult(
        assessment_id=assessment.id,
        overall_summary=overall_summary,
        module_results=module_results,
        general_recommendations=general_recommendations,
        safety_messages=safety_messages,
        medical_disclaimer=MEDICAL_DISCLAIMER,
        generated_at=assessment.created_at or date.today(),
    )
44