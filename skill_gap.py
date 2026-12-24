
# ==========================================
# PERSONALIZED SKILL GAP ANALYSIS
# ==========================================

CAREER_TARGETS = {

    "Software Developer": {
        "programming": 5,
        "mathematics": 3,
        "communication": 3,
        "creativity": 3,
        "analytical_thinking": 4
    },

    "Data Analyst": {
        "programming": 4,
        "mathematics": 4,
        "communication": 4,
        "creativity": 2,
        "analytical_thinking": 5
    },

    "UI/UX Designer": {
        "programming": 2,
        "mathematics": 2,
        "communication": 4,
        "creativity": 5,
        "analytical_thinking": 3
    },

    "Business Analyst": {
        "programming": 2,
        "mathematics": 3,
        "communication": 5,
        "creativity": 3,
        "analytical_thinking": 4
    }

}


SKILL_SUGGESTIONS = {

    "programming":
        "Practice Python and solve coding problems regularly.",

    "mathematics":
        "Revise mathematical concepts and practice logical problems.",

    "communication":
        "Practice presentations and professional communication.",

    "creativity":
        "Work on design exercises and creative problem-solving projects.",

    "analytical_thinking":
        "Practice data analysis, reasoning and real-world case studies."

}


def analyze_skill_gap(student_data, career):

    targets = CAREER_TARGETS.get(career, {})

    results = []

    for skill, target in targets.items():

        current = int(student_data.get(skill, 0))

        gap = max(0, target - current)

        if gap == 0:

            status = "Meets Target"

            suggestion = (
                "Continue practicing to maintain and develop this skill."
            )

        else:

            status = "Needs Improvement"

            suggestion = SKILL_SUGGESTIONS.get(
                skill,
                "Practice this skill regularly."
            )

        results.append({

            "skill": skill.replace("_", " ").title(),

            "current": current,

            "target": target,

            "gap": gap,

            "status": status,

            "suggestion": suggestion

        })

    results.sort(
        key=lambda item: item["gap"],
        reverse=True
    )

    return results
