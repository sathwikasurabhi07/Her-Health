from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/api/stages",
    tags=["life stages"],
)


LIFE_STAGES = [
    {
        "name": "Childhood",
        "min_age": 1,
        "max_age": 12,
        "description": "Focus on growth, balanced nutrition, "
                       "sleep, and healthy daily habits.",
    },
    {
        "name": "Adolescence",
        "min_age": 13,
        "max_age": 17,
        "description": "Focus on growth, nutrition, sleep, "
                       "emotional wellbeing, and self-care.",
    },
    {
        "name": "Young Adulthood",
        "min_age": 18,
        "max_age": 25,
        "description": "Build sustainable habits around "
                       "nutrition, movement, sleep, and wellbeing.",
    },
    {
        "name": "Adulthood",
        "min_age": 26,
        "max_age": 39,
        "description": "Maintain healthy routines and "
                       "prioritize preventive healthcare.",
    },
    {
        "name": "Midlife",
        "min_age": 40,
        "max_age": 59,
        "description": "Pay attention to changing health needs, "
                       "regular checkups, sleep, and wellbeing.",
    },
    {
        "name": "Older Adulthood",
        "min_age": 60,
        "max_age": 120,
        "description": "Focus on maintaining strength, "
                       "nutrition, social connection, and wellbeing.",
    },
]


@router.get("/")
def get_all_life_stages():
    return {
        "total_stages": len(LIFE_STAGES),
        "life_stages": LIFE_STAGES,
    }


@router.get("/{age}")
def get_life_stage_by_age(age: int):
    if age < 1 or age > 120:
        raise HTTPException(
            status_code=422,
            detail="Age must be between 1 and 120.",
        )

    for stage in LIFE_STAGES:
        if stage["min_age"] <= age <= stage["max_age"]:
            return {
                "age": age,
                "life_stage": stage,
                "disclaimer": (
                    "These age ranges are general categories, "
                    "not a medical assessment."
                ),
            }

    raise HTTPException(
        status_code=404,
        detail="Life stage not found.",
    )