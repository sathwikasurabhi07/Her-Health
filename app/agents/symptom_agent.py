
from collections import Counter


# =====================================
# EXTRACT SYMPTOMS FROM AN ASSESSMENT
# =====================================

def extract_symptoms(assessment):
    symptoms = set()

    symptom_fields = [
        "symptoms",
        "menstrual_symptoms",
        "pms_symptoms",
        "pregnancy_symptoms",
        "postpartum_symptoms",
        "post_abortion_symptoms",
        "pcos_symptoms",
        "menopause_symptoms",
    ]

    for field in symptom_fields:
        values = getattr(assessment, field, None)

        if isinstance(values, list):
            symptoms.update(
                str(value).strip().lower()
                for value in values
                if value
            )

    return symptoms


# =====================================
# SYMPTOM PATTERN ANALYSIS AGENT
# =====================================

def analyze_symptom_patterns(assessments):

    if not assessments:
        return {
            "message": "No assessment history available.",
            "recurring_symptoms": [],
            "new_symptoms": [],
            "total_assessments_analyzed": 0,
            "disclaimer": (
                "Symptom patterns are informational "
                "and do not diagnose medical conditions."
            ),
        }

    # Assessments are expected newest first.
    chronological_assessments = list(reversed(assessments))

    symptom_history = [
        extract_symptoms(assessment)
        for assessment in chronological_assessments
    ]

    symptom_counts = Counter()

    for symptoms in symptom_history:
        symptom_counts.update(symptoms)

    # Recurring symptoms appear in at least two assessments.
    recurring_symptoms = sorted(
        symptom
        for symptom, count in symptom_counts.items()
        if count >= 2
    )

    # Compare the latest assessment with the previous one.
    if len(symptom_history) >= 2:
        previous_symptoms = symptom_history[-2]
        latest_symptoms = symptom_history[-1]

        new_symptoms = sorted(
            latest_symptoms - previous_symptoms
        )

        message = "Symptom pattern analysis completed."

    else:
        new_symptoms = []

        message = (
            "One assessment is available. "
            "It will be used as the baseline for future comparisons."
        )

    return {
        "message": message,
        "recurring_symptoms": recurring_symptoms,
        "new_symptoms": new_symptoms,
        "total_assessments_analyzed": len(assessments),
        "disclaimer": (
            "These patterns describe reported symptoms only. "
            "They do not diagnose medical conditions."
        ),
    }
