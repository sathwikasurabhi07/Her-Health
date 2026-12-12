
import re


# =====================================
# HERHEALTH MEDICAL SAFETY AGENT
# =====================================

# These are warning patterns, not a complete
# medical triage checklist.

URGENT_WARNING_PATTERNS = {
    "chest pain": [
        r"\bsevere chest pain\b",
        r"\bchest pain\b",
        r"\bcrushing chest pain\b",
    ],

    "breathing difficulty": [
        r"\bdifficulty breathing\b",
        r"\btrouble breathing\b",
        r"\bcannot breathe\b",
        r"\bcan't breathe\b",
        r"\bshortness of breath\b",
        r"\bstruggling to breathe\b",
    ],

    "fainting or loss of consciousness": [
        r"\bfainting\b",
        r"\bfainted\b",
        r"\bpassed out\b",
        r"\bunconscious\b",
        r"\blost consciousness\b",
    ],

    "seizure": [
        r"\bseizure\b",
        r"\bhaving a fit\b",
    ],

    "heavy bleeding": [
        r"\bheavy vaginal bleeding\b",
        r"\bheavy menstrual bleeding\b",
        r"\bheavy bleeding\b",
        r"\bexcessive bleeding\b",
        r"\bover bleeding\b",
        r"\bbleeding heavily\b",
        r"\bsevere bleeding\b",
        r"\bunusually heavy bleeding\b",
        r"\bsoaking (?:through )?(?:a |one )?(?:pad|pads|tampon|tampons)\b",
        r"\bbleeding through (?:a |one )?(?:pad|pads)\b",
        r"\bbleeding that won't stop\b",
    ],

    "severe abdominal or pelvic pain": [
        r"\bsevere abdominal pain\b",
        r"\bextreme abdominal pain\b",
        r"\bunbearable abdominal pain\b",
        r"\bsevere stomach pain\b",
        r"\bsevere pelvic pain\b",
        r"\bextreme pelvic pain\b",
        r"\bunbearable pelvic pain\b",
    ],

    "severe back pain": [
        r"\bsevere back pain\b",
        r"\bextreme back pain\b",
        r"\bunbearable back pain\b",
        r"\bexcruciating back pain\b",
        r"\bexcessive back pain\b",
        r"\bback pain so severe\b",
    ],

    "self-harm or suicide concern": [
        r"\bthoughts of suicide\b",
        r"\bsuicidal thoughts\b",
        r"\bwant to kill myself\b",
        r"\bkill myself\b",
        r"\bself harm\b",
        r"\bself-harm\b",
        r"\bhurt myself\b",
    ],
}


# =====================================
# SCREEN USER'S QUESTION
# =====================================

def screen_health_question(question):

    if not question or not question.strip():
        return {
            "safety_status": "invalid_input",
            "urgent_warning_detected": False,
            "matched_warnings": [],
            "message": "Please enter a health-related question."
        }

    # Normalize text and remove punctuation variations.
    normalized_question = question.lower().strip()
    normalized_question = re.sub(r"[-_/]+", " ", normalized_question)
    normalized_question = re.sub(r"[^\w\s']", " ", normalized_question)
    normalized_question = re.sub(r"\s+", " ", normalized_question)

    matched_warnings = []

    # Check every warning category.
    for category, patterns in URGENT_WARNING_PATTERNS.items():

        for pattern in patterns:

            if re.search(pattern, normalized_question):
                matched_warnings.append(category)
                break

    # Remove duplicate warning categories.
    matched_warnings = list(dict.fromkeys(matched_warnings))

    if matched_warnings:
        return {
            "safety_status": "urgent_review",
            "urgent_warning_detected": True,
            "matched_warnings": matched_warnings,
            "message": (
                "Your message mentions a potentially urgent "
                "symptom or safety concern. Please seek prompt "
                "professional medical assessment. If you may "
                "be in immediate danger, contact local emergency "
                "services or go to the nearest emergency department."
            )
        }

    return {
        "safety_status": "no_keyword_warning_detected",
        "urgent_warning_detected": False,
        "matched_warnings": [],
        "message": (
            "No listed warning phrases were detected. "
            "This does not rule out a medical emergency or "
            "replace professional medical assessment."
        )
    }
