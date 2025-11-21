# ================================
# ai_career_companion_pro.py
# Single-file Streamlit app (all 3 features)
# ================================

import streamlit as st
from textblob import TextBlob

# =========================================
# 1) CAREER PATH PREDICTOR (simple NLP rules)
# =========================================
def predict_career(description):
    description = description.lower()
    # Priority matching: look for keywords
    if any(k in description for k in ["design", "figma", "ux", "ui", "prototype"]):
        return "🎨 UI/UX Designer"
    if any(k in description for k in ["data", "analys", "pandas", "statistics", "model"]):
        return "📊 Data Scientist"
    if any(k in description for k in ["cloud", "aws", "gcp", "azure", "kubernetes", "docker"]):
        return "☁️ Cloud Engineer"
    if any(k in description for k in ["security", "penetration", "ethical hack", "cyber"]):
        return "🔐 Cybersecurity Analyst"
    if any(k in description for k in ["network", "routing", "switch", "lan", "wan"]):
        return "🌐 Network Engineer"
    if any(k in description for k in ["web", "frontend", "backend", "react", "node", "flask", "django"]):
        return "💻 Full-Stack Developer"
    if any(k in description for k in ["machine learning", "deep learning", "nlp", "transformer", "llm"]):
        return "🧠 AI/ML Engineer"
    return "👩‍💻 Software Developer (general)"

# =========================================
# 2) BURNOUT DETECTOR (behavior heuristics)
# =========================================
def sentiment_score(text):
    if not text or text.strip()=="":
        return 0.0
    return TextBlob(text).sentiment.polarity  # -1 .. +1

def detect_burnout(activity, sleep_hours, task_delay_score, sample_text):
    """
    Inputs:
      activity: 1-10 (self-rated recent productivity/activity)
      sleep_hours: average sleep per day
      task_delay_score: 0-10 (how often you delay tasks; 10 = always)
      sample_text: small text sample for sentiment analysis
    Returns: risk label + numeric score (0-10)
    """
    sent = sentiment_score(sample_text)  # -1..1
    # Map sentiment to 0..2 (negative -> higher risk)
    sent_factor = (1 - sent)  # if sent = -1 -> 2, if sent = +1 -> 0
    # Compose score components (weights chosen for demo)
    score = (task_delay_score * 0.45) + ((10 - sleep_hours) * 0.25) + ((10 - activity) * 0.2) + (sent_factor * 0.5)
    # Normalize rough range to 0..10
    score = max(0.0, min(10.0, score))
    if score < 3.5:
        return "Low 🔋 (OK)", score
    if score < 6.5:
        return "Moderate ⚠️ (Consider rest)", score
    return "High 🧯 (Take a break/support)", score

# =========================================
# 3) SKILL GAP ANALYZER (keyword matching)
# =========================================
DEFAULT_SKILL_SET = [
    "python","sql","java","c++","cloud","aws","gcp","azure","docker","kubernetes",
    "machine learning","deep learning","nlp","data analysis","pandas","numpy",
    "javascript","react","html","css","ui/ux","figma","api","rest","git","linux",
    "cybersecurity","penetration testing","networking","flask","django"
]

def analyze_skill_gap(job_desc, skills_input):
    jd = job_desc.lower()
    user_skills = [s.strip().lower() for s in skills_input.split(",") if s.strip()]
    # Find which skills from default set appear in job description
    required = [s for s in DEFAULT_SKILL_SET if s in jd]
    # If no skills detected from default set, try to detect word tokens of interest
    if not required:
        # naive token-based near matches (split jd into words)
        words = set(jd.replace("(", " ").replace(")", " ").replace("/", " ").replace("-", " ").split())
        required = [s for s in DEFAULT_SKILL_SET if any(tok in words for tok in s.split())]
    missing = [s for s in required if s not in user_skills]
    # Build a simple prioritized roadmap: most important missing first (alphabetical for demo)
    roadmap = []
    for m in missing:
        roadmap.append(f"• Learn/practice **{m}** — take a short course and make a mini-project demonstrating it.")
    if not missing and required:
        roadmap.append("✅ You already cover the primary skills mentioned in this JD.")
    if not required:
        roadmap.append("⚠️ No clear skills detected in the job description. Try pasting a longer or more detailed JD.")
    return required, missing, roadmap

# =========================================
# STREAMLIT UI (single-file app)
# =========================================
st.set_page_config(page_title="AI Career Companion Pro", layout="wide")
st.title("🤖 AI Career Companion Pro — Single File")
st.write("One app with three features: Career Path Predictor, Burnout Detector, and Skill Gap Analyzer.")

menu = st.sidebar.radio("Choose tool", ["Career Path Predictor", "Burnout Detector", "Skill Gap Analyzer"])

# ---- Career Path Predictor UI ----
if menu == "Career Path Predictor":
    st.header("🎯 Career Path Predictor")
    st.write("Describe yourself, your interests, or how you like to learn. Example: 'I enjoy solving puzzles, like small practical projects, and hate long theory.'")
    description = st.text_area("Describe yourself (1–3 sentences):", height=140)
    extra = st.text_input("Favorite subjects or activities (comma separated):", "")
    coding_hours = st.slider("Avg coding hours per day (estimate)", 0, 12, 2)
    reading_hours = st.slider("Avg study/reading hours per day", 0, 12, 1)
    attention = st.slider("Self-rated attention/focus (1-10)", 1, 10, 6)

    if st.button("Predict Career"):
        text = description + " " + extra
        # For a single-file demo we use rule-based + simple heuristics
        suggestion = predict_career(text)
        st.success(f"Suggested: {suggestion}")
        st.markdown("**Why this fits:**")
        # simple heuristics explanation
        if "Data" in suggestion or "Data" in suggestion or "Scientist" in suggestion:
            st.write("- You mentioned analysis / puzzles / data-like keywords or high coding hours.")
        if "UI/UX" in suggestion:
            st.write("- You mentioned design/creative keywords or interest in visual details.")
        if "Cloud" in suggestion:
            st.write("- You referenced servers, cloud, or deployment-like interests.")
        st.markdown("**Suggested next steps (beginner → intermediate):**")
        if "Data Scientist" in suggestion:
            st.write("1. Learn Python basics → 2. Pandas → 3. Small ML project (classification/regression) → 4. Put on GitHub.")
        elif "UI/UX" in suggestion:
            st.write("1. Learn Figma basics → 2. Build 3 UI screens → 3. Publish a portfolio.")
        elif "Cloud" in suggestion:
            st.write("1. Learn Docker → 2. AWS free tier → 3. Deploy a small web app.")
        else:
            st.write("1. Pick a small project (2–4 days) → 2. Use GitHub → 3. Write a README explaining your impact.")

# ---- Burnout Detector UI ----
elif menu == "Burnout Detector":
    st.header("🩺 Early Burnout Detector (Demo)")
    st.write("Enter simple aggregated behavior — **this is a demo** and not a medical diagnosis.")
    c1, c2 = st.columns(2)
    with c1:
        activity = st.slider("Recent activity/productivity (1=low,10=high)", 1, 10, 6)
        sleep = st.slider("Average sleep per day (hours)", 0, 12, 7)
    with c2:
        delay = st.slider("Task delay frequency (0=never,10=always)", 0, 10, 2)
        sample_text = st.text_area("A short recent message you wrote (optional) — helps sentiment detection", "I am very tired but trying to finish tasks.")
    if st.button("Assess Burnout Risk"):
        label, score = detect_burnout(activity, sleep, delay, sample_text)
        st.metric("Burnout score (0–10)", f"{score:.2f}", delta=None)
        if "High" in label:
            st.error(label)
            st.write("Take a break now. Contact a friend, family, or counselor if you feel overwhelmed.")
            st.write("- Short immediate steps: step away for 20 minutes, hydrate, sleep, stretch.")
        elif "Moderate" in label:
            st.warning(label)
            st.write("- Consider reducing late-night work, set fixed work hours, and improve sleep hygiene.")
        else:
            st.success(label)
            st.write("- Keep monitoring. Maintain healthy habits.")

# ---- Skill Gap Analyzer UI ----
elif menu == "Skill Gap Analyzer":
    st.header("📊 Job Description → Skill Gap Analyzer")
    st.write("Paste a job description and your skills (comma-separated). The app will try to detect required skills and show what you miss.")
    jd = st.text_area("Paste the Job Description here (copy from job posting):", height=220)
    your_skills = st.text_area("Your skills (comma-separated):", "python, pandas, sql")
    if st.button("Analyze Skill Gaps"):
        if not jd.strip():
            st.warning("Please paste a job description.")
        else:
            required, missing, roadmap = analyze_skill_gap(jd, your_skills)
            st.subheader("Skills detected in job description:")
            if required:
                st.write(", ".join(required))
            else:
                st.write("No clear matches found for popular skills (try a longer JD).")
            st.subheader("Your missing skills (priority):")
            if missing:
                st.write(", ".join(missing))
            else:
                st.success("No major missing skills detected from the standard skill list.")
            st.subheader("Suggested Roadmap:")
            for r in roadmap:
                st.write(r)

# Footer
st.markdown("---")
st.caption("AI Career Companion Pro — single file demo. Built with Streamlit.")

