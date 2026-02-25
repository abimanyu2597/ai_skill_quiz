from question_bank import QUESTION_BANK

def select_next_question(state, role_skills):

    asked = state["asked_questions"]

    skill_order = sorted(
        role_skills.keys(),
        key=lambda s: (state["confidence"][s], -role_skills[s]["weight"])
    )

    for skill in skill_order:
        for q in QUESTION_BANK:
            if q["skill"] == skill and q["question"] not in asked:
                return q

    return None