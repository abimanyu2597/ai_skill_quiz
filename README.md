# AI Skill Quiz (Adaptive)

An interactive, role-based AI skills assessment built with **Python + Streamlit**.

The application dynamically evaluates a user's strengths and skill gaps using an adaptive quiz engine rather than a static questionnaire.

---

## 🚀 Features

- Role-based AI skill evaluation
- Adaptive question selection (not static)
- Confidence scoring per skill
- Strength & gap identification
- High-priority focus detection
- Lightweight, fast Streamlit UI

---

## 🎯 Supported Roles

The quiz currently supports:

1. **GenAI Engineer**
2. **Agentic AI Engineer**
3. **Data Scientist**
4. **Data Engineer**
5. **Python Developer**

Each role uses a custom skill map with criticality and weights.

---

## 🧠 How It Works

1. User selects a role track.
2. Quiz engine selects questions based on:
   - Lowest confidence skills
   - Skill importance (weights)
   - Previously asked questions
3. Confidence scores update after each answer.
4. Final report shows:
   - Strengths
   - Skill gaps
   - Critical focus areas

---

## 🛠 Tech Stack

- Python
- Streamlit
- Rule-based scoring engine
- Lightweight adaptive logic

---

## ▶️ Run Locally

Clone the repository:

```bash
git clone https://github.com/abimanyu2597/ai_skill_quiz.git
cd ai-skill-quiz


Create virtual environment:

python3 -m venv .venv
source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Run the app:

streamlit run app/app.py

# ai_skill_quiz
