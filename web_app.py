import streamlit as st

ROLE_SKILLS = {
    "web developer": ["html", "css", "javascript", "react", "git", "node", "sql"],
    "ai engineer": ["python", "numpy", "pandas", "machine learning", "deep learning", "git", "api"],
    "data analyst": ["excel", "sql", "python", "pandas", "power bi", "tableau", "statistics"],
}

ROADMAPS = {
"web developer": [
            "Step 1: Learn the fundamentals of HTML, CSS, and JavaScript (3-4 weeks)",
            "Step 2: Build responsive websites and 2-3 small projects",
            "Step 3: Learn a framework such as React or Next.js",
            "Step 4: Understand backend development (Node.js, Flask, or FastAPI) and databases",
            "Step 5: Build a portfolio website and upload your work to GitHub",
        ],
        "ai engineer": [
            "Step 1: Build a strong foundation in Python programming and basic math/statistics",
            "Step 2: Learn NumPy, Pandas, and data visualization libraries",
            "Step 3: Practice machine learning algorithms using Scikit-learn",
            "Step 4: Learn deep learning (PyTorch/TensorFlow) and generative AI APIs",
        "Step 5: Build and showcase real-world AI projects",
    ],
    "data analyst": [
        "Step 1: Master Microsoft Excel and SQL queries",
       "Step 2: Learn data cleaning and analysis using Python (Pandas, Matplotlib)",
            "Step 3: Build interactive dashboards in Power BI or Tableau",
            "Step 4: Analyze 3-4 real datasets and prepare case studies",
            "Step 5: Share your data portfolio on LinkedIn and GitHub",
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
      f"Step 1: List the core concepts and tools for '{goal}'",
            "Step 2: Learn the basics from online tutorials and official documentation",
            "Step 3: Practice by building 2-3 hands-on mini-projects",
            "Step 4: Showcase your work as a portfolio on GitHub and LinkedIn",
       "Step 5: Start applying for entry-level jobs or internships",
    ]


def main():
    st.set_page_config(page_title="CareerMate-AI", page_icon="🚀", layout="centered")
    st.title("🚀 CareerMate-AI")
    st.caption("Explore your career roadmap, skill gaps, and CV tips in one place")

    name = st.text_input("Enter your name", placeholder="For example: Sidra")

    goal_choice = st.selectbox(
        "Choose your career goal",
        ["Web Developer", "AI Engineer", "Data Analyst", "Custom Goal"],
    )

    if goal_choice == "Custom Goal":
        goal = st.text_input("Enter your custom career goal", placeholder="For example: UI/UX Designer")
    else:
        goal = goal_choice

    skills_text = st.text_input(
        "Enter your skills separated by commas (,)",
        placeholder="For example: python, sql, excel",
    )

    cv_summary = st.text_area(
        "Enter your CV summary or experience",
        placeholder="Write 2-3 lines about your projects or background...",
        height=100,
    )

    if st.button("Generate Career Plan"):
        if not goal.strip():
           st.warning("Please enter or select your career goal.")
            return

        display_name = name.strip() if name.strip() else "Friend"
            st.success(f"Thank you, {display_name}! Your career plan for '{goal}' is ready.")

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

           st.write(f"**Matched Skills ({len(matched)}/{len(required)}):** {', '.join(matched) if matched else 'None yet'}")
            st.write(f"**Missing Skills:** {', '.join(missing) if missing else 'No missing skills — great job!'}")
        else:
            st.write(f"**Your Skills:** {', '.join(user_skills) if user_skills else 'No skills entered'}")

        st.subheader("📝 CV Tips & Sample Summary")
        clean_cv = cv_summary.strip()
        if len(clean_cv) < 30:
           st.write("- Expand your CV summary with a bit more detail (at least 2-3 lines).")
        if not any(char.isdigit() for char in clean_cv):
            st.write("- Include numbers or measurable results in your CV (for example: 'Built 2 projects').")
        st.write("- Always include the tools used and a GitHub or portfolio link for each project.")

        if key in CV_TEMPLATES:                             
            st.info(f"**Sample Summary ({goal}):** {CV_TEMPLATES[key]}")
        else:
            st.warning("Sample CV template is not available.")

if __name__ == "__main__":
    main()
