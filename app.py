
import streamlit as st
import re
from modules.roadmaps import render_roadmap_page
from datetime import date

from database import (
    initialize_database,
    save_student,
    get_student,
    get_all_opportunities,
    save_opportunity,
    get_saved_opportunities,
    remove_saved_opportunity,
    get_saved_ids
)

st.set_page_config(
    page_title="ApplyMate 360",
    page_icon="🎓",
    layout="wide"
)

initialize_database()

st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    padding: 28px;
    border-radius: 16px;
    background: linear-gradient(120deg, #172554, #2563eb);
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 36px;
}

.hero p {
    color: #e0e7ff;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)

BRANCHES = [
    "Computer Science Engineering (CSE)",
    "Information Science Engineering (ISE)",
    "Electronics and Communication Engineering (ECE)",
    "Electrical and Electronics Engineering (EEE)",
    "Mechanical Engineering",
    "Civil Engineering",
    "Artificial Intelligence and Machine Learning (AIML)",
    "Biotechnology",
    "Other"
]

YEARS = ["1st Year", "2nd Year", "3rd Year", "4th Year"]

CATEGORIES = [
    "Internship", "Job", "Hackathon",
    "Scholarship", "Research", "Certification"
]


# =====================================================
# SMART MATCH ENGINE
# =====================================================

def calculate_match(student, opportunity):

    branch = student["branch"]
    year = student["academic_year"]

    eligible_branches = opportunity["eligible_branches"].split(";")
    eligible_years = opportunity["eligible_years"].split(";")

    branch_match = (
        "ALL" in eligible_branches
        or branch in eligible_branches
    )

    year_match = year in eligible_years

    student_skills = {
        skill.strip().lower()
        for skill in (student["skills"] or "").split(",")
        if skill.strip()
    }

    required_skills = [
        skill.strip()
        for skill in (opportunity["required_skills"] or "").split(";")
        if skill.strip()
    ]

    matched_skills = [
        skill for skill in required_skills
        if skill.lower() in student_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill.lower() not in student_skills
    ]

    skill_score = (
        len(matched_skills) / len(required_skills) * 40
        if required_skills else 40
    )

    score = (
        (35 if branch_match else 0)
        + (25 if year_match else 0)
        + skill_score
    )

    eligible = branch_match and year_match

    return {
        "score": round(score),
        "eligible": eligible,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "branch_match": branch_match,
        "year_match": year_match
    }


def display_opportunity(opportunity):

    st.subheader(opportunity["title"])

    st.write("**Organisation:**", opportunity["organization"])

    st.caption(
        f"{opportunity['category']} | DEMONSTRATION DATA"
    )

    st.write(opportunity["description"])

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Deadline:**", opportunity["deadline"])

    with col2:
        st.write("**Stipend / Reward:**", opportunity["stipend"])

    st.write(
        "**Required skills:**",
        opportunity["required_skills"].replace(";", ", ")
    )

    st.link_button(
        "View Demo Application Page",
        opportunity["application_url"]
    )


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🎓 ApplyMate 360")
st.sidebar.caption("Discover. Develop. Apply. Succeed.")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
    "Home",
    "Student Profile",
    "Opportunity Hub",
    "Smart Match",
    "Saved Opportunities",
    "Career Roadmaps"
]
)

st.sidebar.divider()
st.sidebar.caption("Your personalised career ecosystem")


# =====================================================
# HOME
# =====================================================

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to ApplyMate 360 🚀</h1>
        <p>
        Your personalised engineering career ecosystem.
        Discover opportunities, develop skills and build
        your future with confidence.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    col1.metric("Opportunity Categories", "6")
    col2.metric("Career Modules", "6")
    col3.metric("Engineering Branches", "9")

    st.divider()

    st.subheader("Explore ApplyMate 360")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🔍 **Opportunity Hub**\n\nDiscover relevant opportunities.")
        st.info("📚 **Career Roadmaps**\n\nFollow structured learning paths.")
        st.info("🎯 **Skill Gap Analyzer**\n\nIdentify missing skills.")

    with col2:
        st.info("📊 **Smart Match**\n\nFind opportunities that match your profile.")
        st.info("🧭 **Career Compass**\n\nExplore career possibilities.")
        st.info("📁 **Application Tracker**\n\nTrack your applications.")

    st.caption("ApplyMate 360 | AI-powered student career ecosystem")


# =====================================================
# STUDENT PROFILE
# =====================================================

elif page == "Student Profile":

    st.title("👤 Student Registration")

    with st.form("student_registration"):

        name = st.text_input("Full Name")
        email = st.text_input("Email Address")

        branch = st.selectbox("Engineering Branch", BRANCHES)
        academic_year = st.selectbox("Academic Year", YEARS)

        college = st.text_input("College Name")

        skills = st.text_input(
            "Your Skills",
            placeholder="Python, SQL, Verilog, C"
        )

        interests = st.multiselect(
            "Career Interests",
            [
                "Software Development",
                "Artificial Intelligence",
                "Data Science",
                "Cybersecurity",
                "VLSI Design and Verification",
                "Embedded Systems",
                "Mechanical Design",
                "Robotics",
                "Civil Engineering",
                "Electrical Design",
                "Research",
                "Entrepreneurship"
            ]
        )

        submitted = st.form_submit_button(
            "Save My Profile",
            use_container_width=True
        )

        if submitted:

            if not name.strip():
                st.error("Enter your name.")

            elif not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email.strip()
            ):
                st.error("Enter a valid email.")

            elif not college.strip():
                st.error("Enter your college name.")

            else:

                save_student(
                    name.strip(),
                    email.strip().lower(),
                    branch,
                    academic_year,
                    college.strip(),
                    skills.strip(),
                    ", ".join(interests)
                )

                st.success("Profile saved successfully!")
                st.balloons()

    st.divider()

    st.subheader("View Your Saved Profile")

    search_email = st.text_input("Registered email")

    if st.button("View Profile"):

        student = get_student(search_email.strip().lower())

        if student:

            for key, label in [
                ("name", "Name"),
                ("email", "Email"),
                ("branch", "Branch"),
                ("academic_year", "Academic Year"),
                ("college", "College"),
                ("skills", "Skills"),
                ("interests", "Interests")
            ]:
                st.write(f"**{label}:**", student[key])

        else:
            st.warning("Profile not found.")


# =====================================================
# OPPORTUNITY HUB
# =====================================================

elif page == "Opportunity Hub":

    st.title("🔍 Opportunity Hub")

    st.write(
        "Discover opportunities across all engineering branches."
    )

    st.warning(
        "DEMO MODE: All listed opportunities are sample records. "
        "They are not verified live openings."
    )

    opportunities = get_all_opportunities()

    col1, col2 = st.columns(2)

    with col1:
        selected_branch = st.selectbox(
            "Engineering Branch",
            ["All Branches"] + BRANCHES
        )

    with col2:
        selected_year = st.selectbox(
            "Academic Year",
            ["All Years"] + YEARS
        )

    col3, col4 = st.columns(2)

    with col3:
        selected_category = st.selectbox(
            "Category",
            ["All Categories"] + CATEGORIES
        )

    with col4:
        search = st.text_input("Search opportunities")

    email = st.text_input(
        "Registered email (to save opportunities)",
        key="hub_email"
    )

    student = get_student(email.strip().lower()) if email.strip() else None

    if student:
        saved_ids = get_saved_ids(email.strip().lower())
    else:
        saved_ids = set()

    filtered = []

    for opportunity in opportunities:

        branches = opportunity["eligible_branches"].split(";")
        years = opportunity["eligible_years"].split(";")

        if (
            selected_branch != "All Branches"
            and "ALL" not in branches
            and selected_branch not in branches
        ):
            continue

        if (
            selected_year != "All Years"
            and selected_year not in years
        ):
            continue

        if (
            selected_category != "All Categories"
            and selected_category != opportunity["category"]
        ):
            continue

        searchable = (
            opportunity["title"] + " "
            + opportunity["organization"] + " "
            + opportunity["description"] + " "
            + opportunity["required_skills"]
        ).lower()

        if search.strip() and search.lower() not in searchable:
            continue

        filtered.append(opportunity)

    st.divider()
    st.metric("Matching Opportunities", len(filtered))

    for opportunity in filtered:

        with st.container(border=True):

            display_opportunity(opportunity)

            if student:

                if opportunity["id"] in saved_ids:

                    st.success("Already saved")

                else:

                    if st.button(
                        "☆ Save Opportunity",
                        key=f"hub_save_{opportunity['id']}"
                    ):

                        save_opportunity(
                            student["email"],
                            opportunity["id"]
                        )

                        st.success("Opportunity saved!")
                        st.rerun()

            else:
                st.caption(
                    "Enter a registered email above to save opportunities."
                )


# =====================================================
# SMART MATCH
# =====================================================

elif page == "Smart Match":

    st.title("🎯 Smart Match Engine")

    st.write(
        "Find opportunities that match your academic profile and skills."
    )

    email = st.text_input(
        "Enter your registered email",
        key="match_email"
    )

    if email.strip():

        student = get_student(email.strip().lower())

        if not student:

            st.error("No profile found. Register your profile first.")

        else:

            st.success(
                f"Profile loaded: {student['name']} | "
                f"{student['branch']} | {student['academic_year']}"
            )

            st.write("**Your current skills:**", student["skills"] or "No skills entered")

            opportunities = get_all_opportunities()

            results = []

            for opportunity in opportunities:

                result = calculate_match(student, opportunity)

                results.append((opportunity, result))

            results.sort(
                key=lambda item: (
                    item[1]["eligible"],
                    item[1]["score"]
                ),
                reverse=True
            )

            eligible_results = [
                item for item in results if item[1]["eligible"]
            ]

            st.divider()

            col1, col2, col3 = st.columns(3)

            col1.metric("Opportunities Analysed", len(results))
            col2.metric("Eligible Opportunities", len(eligible_results))
            col3.metric(
                "Average Eligible Match",
                f"{round(sum(r['score'] for _, r in eligible_results) / len(eligible_results))}%"
                if eligible_results else "N/A"
            )

            st.divider()

            st.subheader("Your Recommended Opportunities")

            for opportunity, result in results:

                with st.container(border=True):

                    st.subheader(opportunity["title"])

                    st.write(
                        f"**Organisation:** {opportunity['organization']}"
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        st.metric(
                            "Match Score",
                            f"{result['score']}%"
                        )

                    with col2:

                        if result["eligible"]:
                            st.success("Eligible")
                        else:
                            st.error("Not Eligible")

                    st.progress(result["score"] / 100)

                    if not result["branch_match"]:
                        st.error("Your engineering branch is not eligible.")

                    if not result["year_match"]:
                        st.error("Your academic year is not eligible.")

                    if result["eligible"]:

                        st.markdown("**Skills you already have**")

                        if result["matched_skills"]:
                            st.write(", ".join(result["matched_skills"]))
                        else:
                            st.write("No matching skills yet.")

                        st.markdown("**Skills you need to develop**")

                        if result["missing_skills"]:
                            st.write(", ".join(result["missing_skills"]))
                        else:
                            st.write("You have all listed required skills!")

                    st.caption(
                        "Score = Branch (35) + Year (25) + "
                        "Skill Match (40). This is a rule-based estimate, "
                        "not a hiring probability."
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        st.write("**Deadline:**", opportunity["deadline"])

                    with col2:
                        st.write("**Category:**", opportunity["category"])

                    if st.button(
                        "☆ Save Opportunity",
                        key=f"match_save_{opportunity['id']}"
                    ):

                        save_opportunity(
                            student["email"],
                            opportunity["id"]
                        )

                        st.success("Opportunity saved!")
                        st.rerun()


# =====================================================
# SAVED OPPORTUNITIES
# =====================================================

elif page == "Saved Opportunities":

    st.title("⭐ Saved Opportunities")

    st.write(
        "Access all the opportunities you have bookmarked."
    )

    email = st.text_input(
        "Enter your registered email",
        key="saved_email"
    )

    if email.strip():

        student = get_student(email.strip().lower())

        if not student:

            st.error("Student profile not found.")

        else:

            saved = get_saved_opportunities(student["email"])

            st.metric("Saved Opportunities", len(saved))

            if not saved:

                st.info(
                    "You haven't saved any opportunities yet. "
                    "Visit the Opportunity Hub to bookmark some."
                )

            for opportunity in saved:

                with st.container(border=True):

                    display_opportunity(opportunity)

                    if st.button(
                        "Remove from Saved",
                        key=f"remove_{opportunity['id']}"
                    ):

                        remove_saved_opportunity(
                            student["email"],
                            opportunity["id"]
                        )

                        st.success("Opportunity removed.")
                        st.rerun()
elif page == "Career Roadmaps":

    render_roadmap_page()