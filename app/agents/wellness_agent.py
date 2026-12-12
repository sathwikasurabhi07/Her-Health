
def generate_wellness_recommendations(assessment):
    """
    Generate general wellness recommendations based on
    the user's health profile.

    This function does not diagnose or prescribe treatment.
    """

    if assessment is None:
        return {
            "message": "No health assessment available.",
            "recommendations": []
        }

    recommendations = []

    # Sleep recommendations
    if assessment.sleep_hours is not None:
        if assessment.sleep_hours < 7:
            recommendations.append({
                "category": "sleep",
                "recommendation": (
                    "Try maintaining a consistent sleep schedule "
                    "and aim for 7–9 hours of sleep."
                )
            })

    # Stress recommendations
    if assessment.stress_level is not None:
        if assessment.stress_level >= 7:
            recommendations.append({
                "category": "stress_management",
                "recommendation": (
                    "Consider relaxation activities such as "
                    "breathing exercises, meditation, or gentle yoga."
                )
            })

    # Physical activity recommendations
    if assessment.activity_level == "sedentary":
        recommendations.append({
            "category": "physical_activity",
            "recommendation": (
                "Consider adding gentle daily movement, "
                "such as walking or stretching, according to your comfort."
            )
        })

    # Dietary recommendations
    if assessment.dietary_preference:
        recommendations.append({
            "category": "nutrition",
            "recommendation": (
                "Maintain a balanced diet that suits your dietary "
                "preferences, including a variety of fruits, vegetables, "
                "whole grains, and protein sources."
            )
        })

    # Life-stage recommendations
    life_stage = assessment.life_stage

    if life_stage == "pregnancy":
        recommendations.append({
            "category": "pregnancy_wellness",
            "recommendation": (
                "Keep up with scheduled prenatal checkups and "
                "discuss nutrition and activity with your healthcare professional."
            )
        })

    elif life_stage == "postpartum":
        recommendations.append({
            "category": "postpartum_wellness",
            "recommendation": (
                "Prioritize rest, gradual recovery, and support "
                "from trusted people during the postpartum period."
            )
        })

    elif life_stage == "perimenopause":
        recommendations.append({
            "category": "perimenopause_wellness",
            "recommendation": (
                "Track changes in sleep, mood, and other symptoms "
                "to discuss with your healthcare professional."
            )
        })

    elif life_stage == "menopause":
        recommendations.append({
            "category": "menopause_wellness",
            "recommendation": (
                "Maintain regular health checkups and track symptoms "
                "that affect your daily wellbeing."
            )
        })

    # General symptom tracking
    recommendations.append({
        "category": "symptom_tracking",
        "recommendation": (
            "Keep a record of symptoms and changes over time "
            "to help identify patterns and discuss concerns with a professional."
        )
    })

    return {
        "message": "Personalized wellness recommendations generated.",
        "life_stage": life_stage,
        "recommendations": recommendations,
        "total_recommendations": len(recommendations),
        "disclaimer": (
            "These are general wellness suggestions, not medical advice "
            "or a substitute for professional healthcare."
        )
    }
