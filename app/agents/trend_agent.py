
def analyze_health_trends(assessments):
    """
    Analyze changes in a user's health metrics
    across previous health assessments.

    This function does not diagnose medical conditions.
    """

    if not assessments:
        return {
            "message": "No assessment history available.",
            "total_assessments_analyzed": 0,
            "trends": {},
            "disclaimer": (
                "Health trends describe recorded data "
                "and do not diagnose medical conditions."
            )
        }

    # Convert newest-first records into chronological order.
    chronological_assessments = list(reversed(assessments))

    def calculate_trend(field):
        values = []

        for assessment in chronological_assessments:
            value = getattr(assessment, field, None)

            if value is not None:
                values.append(value)

        if len(values) < 2:
            return {
                "status": "insufficient_data",
                "values": values,
                "message": "More assessment history is needed."
            }

        first_value = values[0]
        latest_value = values[-1]

        if latest_value > first_value:
            status = "increased"
        elif latest_value < first_value:
            status = "decreased"
        else:
            status = "unchanged"

        return {
            "status": status,
            "first_value": first_value,
            "latest_value": latest_value,
            "change": round(latest_value - first_value, 2)
        }

    trends = {
        "weight_kg": calculate_trend("weight_kg"),
        "sleep_hours": calculate_trend("sleep_hours"),
        "stress_level": calculate_trend("stress_level")
    }

    return {
        "message": "Health trend analysis completed.",
        "total_assessments_analyzed": len(assessments),
        "trends": trends,
        "disclaimer": (
            "These trends describe changes in recorded health data. "
            "They do not indicate or diagnose medical conditions."
        )
    }
