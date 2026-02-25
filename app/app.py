import streamlit as st
from roles import ROLES
from engine import select_next_question
from scoring import update_confidence

st.set_page_config(page_title="AI Skill Quiz", layout="centered")
st.title("AI Skill Quiz (Adaptive)")

role_name = st.selectbox("Select Role Track", list(ROLES.keys()))
role_skills = ROLES[role_name]


def init_quiz_state(selected_role: str, skills: dict) -> dict:
    return {
        "selected_role": selected_role,
        "confidence": {skill: 50 for skill in skills},
        "asked_questions": [],
        "current_q": None,
        "question_count": 0,
        "last_result": None,  # ("Correct ✅" / "Wrong ❌")
    }


# ✅ Initialize state first time OR whenever role changes
if "quiz_state" not in st.session_state:
    st.session_state.quiz_state = init_quiz_state(role_name, role_skills)
else:
    if st.session_state.quiz_state.get("selected_role") != role_name:
        st.session_state.quiz_state = init_quiz_state(role_name, role_skills)

state = st.session_state.quiz_state

col1, col2 = st.columns(2)

with col1:
    if st.button("Start / Next Question"):
        state["current_q"] = select_next_question(state, role_skills)

with col2:
    if st.button("Reset Quiz"):
        st.session_state.quiz_state = init_quiz_state(role_name, role_skills)
        st.rerun()

# Show last result message (if any)
if state.get("last_result"):
    st.info(state["last_result"])

q = state["current_q"]

if q:
    st.subheader(f"Skill: {q['skill']}")
    st.write(q["question"])

    if q["type"] == "mcq":
        user_answer = st.radio("Choose answer", q["options"], key=f"ans_{q['question']}")
    else:
        user_answer = st.text_area("Your answer", key=f"ans_{q['question']}")

    if st.button("Submit Answer"):
        correct = False

        if q["type"] == "mcq":
            correct = (user_answer == q["answer"])
        else:
            # basic fallback scoring for non-mcq if you add later
            correct = bool(user_answer and len(user_answer.strip()) > 10)

        # ✅ safe update
        current_conf = state["confidence"].get(q["skill"], 50)
        state["confidence"][q["skill"]] = update_confidence(current_conf, correct)

        state["asked_questions"].append(q["question"])
        state["question_count"] += 1
        state["last_result"] = "Correct ✅" if correct else "Wrong ❌"

        # Move to next question automatically (optional)
        state["current_q"] = select_next_question(state, role_skills)
        st.rerun()

elif state["question_count"] > 0:
    st.header("Results")

    strengths = [s for s, c in state["confidence"].items() if c >= 75]
    gaps = [s for s, c in state["confidence"].items() if c < 50]

    st.write("**Strengths:**", strengths if strengths else "None yet")
    st.write("**Skill Gaps:**", gaps if gaps else "None")

    # High priority focus = critical gaps first
    critical_gaps = [s for s in gaps if role_skills.get(s, {}).get("critical")]
    if critical_gaps:
        st.write("**High Priority Focus (Critical):**", critical_gaps)
    elif gaps:
        st.write("**Recommended Focus:**", gaps[:2])

    st.write("**Confidence by skill:**")
    st.json(state["confidence"])
else:
    st.write("Click **Start / Next Question** to begin.")