import streamlit as st

ROLE_SKILLS = {
    "web developer": ["html", "css", "javascript", "react", "git", "node", "sql"],
    "ai engineer": ["python", "numpy", "pandas", "machine learning", "deep learning", "git", "api"],
    "data analyst": ["excel", "sql", "python", "pandas", "power bi", "tableau", "statistics"],
}

ROADMAPS = {
    "web developer": [
        "Step 1: HTML, CSS aur JavaScript ke basics seekhein (3-4 weeks)",
        "Step 2: Responsive websites aur 2-3 chotay projects banayein",
        "Step 3: React ya Next.js framework seekhein",
        "Step 4: Backend (Node.js ya Python Flask/FastAPI) aur Database samjhein",
        "Step 5: Apna portfolio website bana kar GitHub par upload karein",
    ],
    "ai engineer": [
        "Step 1: Python programming aur basic math/statistics mazboot karein",
        "Step 2: NumPy, Pandas aur Data Visualization libraries seekhein",
        "Step 3: Machine Learning algorithms (Scikit-learn) par kaam karein",
        "Step 4: Deep Learning (PyTorch/TensorFlow) aur Generative AI APIs seekhein",
        "Step 5: Real-world AI projects bana kar showcase karein",
    ],
    "data analyst": [
        "Step 1: Microsoft Excel aur SQL queries mein maharat hasil karein",
        "Step 2: Python (Pandas, Matplotlib) ke zariye data cleaning seekhein",
        "Step 3: Power BI ya Tableau par interactive dashboards banayein",
        "Step 4: 3-4 real datasets analyze karke case studies tayyar karein",
        "Step 5: LinkedIn aur GitHub par apna data portfolio share karein",
    ],
}

CV_TEMPLATES = {
    "web developer": (
        "Aspiring Web Developer with practical skills in HTML, CSS, JavaScript, and React. "
        "Built responsive web pages and mini-projects with clean UI and version control using Git. "
        "Eager to deliver reliable front-end and full-stack solutions."
    ),
    "ai engineer": (
        "Aspiring AI Engineer with foundational knowledge of Python, data handling, and machine learning workflows. "
        "Focused on building practical AI assistants and data-driven applications with clear problem-solving skills."
    ),
    "data analyst": (
        "Detail-oriented aspiring Data Analyst skilled in Excel, SQL, Python (Pandas), and data visualization. "
        "Experienced in cleaning data, identifying trends, and creating clear reports to support decisions."
    ),
}


def get_roadmap(goal):
    key = goal.strip().lower()
    if key in ROADMAPS:
        return ROADMAPS[key]
    return [
        f"Step 1: '{goal}' ke core concepts aur tools ki list banayein",
        "Step 2: Online tutorials aur documentation se basics seekhein",
        "Step 3: 2-3 practical mini-projects bana kar practice karein",
        "Step 4: Apna kaam GitHub aur LinkedIn par portfolio ki shakal mein lagayein",
        "Step 5: Entry-level jobs ya internships ke liye apply karna shuru karein",
    ]


def main():
    st.set_page_config(page_title="CareerMate-AI", page_icon="🚀", layout="centered")
    st.title("🚀 CareerMate-AI")
    st.caption("Apna career roadmap, skills gap aur CV tips ek jagah dekhein")

    name = st.text_input("Apna naam likhein", placeholder="Maslan: Sidra")

    goal_choice = st.selectbox(
        "Apna career goal chunein",
        ["Web Developer", "AI Engineer", "Data Analyst", "Custom Goal"],
    )

    if goal_choice == "Custom Goal":
        goal = st.text_input("Apna custom career goal likhein", placeholder="Maslan: UI/UX Designer")
    else:
        goal = goal_choice

    skills_text = st.text_input(
        "Apni skills comma (,) se alag karke likhein",
        placeholder="Maslan: python, sql, excel",
    )

    cv_summary = st.text_area(
        "Apni CV summary ya experience likhein",
        placeholder="Apne projects ya background ke baare mein 2-3 lines likhein...",
        height=100,
    )

    if st.button("Generate Career Plan"):
        if not goal.strip():
            st.warning("Please apna career goal likhein ya chunein.")
            return

        display_name = name.strip() if name.strip() else "Dost"
        st.success(f"Shukriya {display_name}! '{goal}' ke liye aapka plan tayyar hai.")

        st.subheader("🗺️ Step-by-Step Career Roadmap")
        for step in get_roadmap(goal):
            st.write(f"- {step}")

        key = goal.strip().lower()
        user_skills = [s.strip().lower() for s in skills_text.split(",") if s.strip()]

        st.subheader("📊 Skills Check")
        if key in ROLE_SKILLS:
            required = ROLE_SKILLS[key]
            matched = [skill for skill in required if skill in user_skills]
            missing = [skill for skill in required if skill not in user_skills]

            st.write(f"**Matched Skills ({len(matched)}/{len(required)}):** {', '.join(matched) if matched else 'Koi nahi'}")
            st.write(f"**Missing Skills:** {', '.join(missing) if missing else 'Koi missing nahi, bahut achha!'}")
        else:
            st.write(f"**Aapki Skills:** {', '.join(user_skills) if user_skills else 'Koi skill darj nahi ki'}")

        st.subheader("📝 CV Tips & Sample Summary")
        clean_cv = cv_summary.strip()
        if len(clean_cv) < 30:
            st.write("- Apni CV summary ko thora aur detail mein likhein (kam az kam 2-3 lines).")
        if not any(char.isdigit() for char in clean_cv):
            st.write("- CV mein numbers/results shamil karein (maslan: '2 projects banaye').")
        st.write("- Har project ke saath tools aur GitHub/portfolio link zaroor shamil karein.")

        if key in CV_TEMPLATES:                             
            st.info(f"**Sample Summary ({goal}):** {CV_TEMPLATES[key]}")
        else:
            st.warning("Sample CV template is not available.")

if __name__ == "__main__":
    main()