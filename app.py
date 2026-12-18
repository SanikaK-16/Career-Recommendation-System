
import streamlit as st

# NEW: extra data and helper functions for the added features
from guidance_data import EXTRA_COURSES, EXTRA_INTERESTS, ACTIVITIES
from guidance_ui import (
    show_stream_guide,
    show_activity_insights,
    show_roadmaps,
    get_activity_interests,
)

# ==========================================
# COURSE / CAREER RECOMMENDER
# ==========================================

st.set_page_config(
    page_title="Course & Career Recommender",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# COURSE DATA
# ==========================================

COURSES = [
    {
        "name": "Computer Science Engineering",
        "career": "Software Developer",
        "interests": ["Programming", "Problem Solving"],
        "subjects": ["Mathematics", "Physics"],
        "description": (
            "Learn programming, algorithms, software development "
            "and computer systems."
        )
    },
    {
        "name": "Artificial Intelligence & Data Science",
        "career": "AI Engineer / Data Analyst",
        "interests": ["Programming", "Problem Solving", "Research"],
        "subjects": ["Mathematics", "Physics"],
        "description": (
            "Explore artificial intelligence, machine learning "
            "and data analysis."
        )
    },
    {
        "name": "Electronics & Robotics",
        "career": "Robotics Engineer",
        "interests": ["Electronics", "Problem Solving"],
        "subjects": ["Physics", "Mathematics"],
        "description": (
            "Explore electronic circuits, sensors, robotics "
            "and automation."
        )
    },
    {
        "name": "Mechanical Engineering",
        "career": "Mechanical Design Engineer",
        "interests": ["Design", "Problem Solving"],
        "subjects": ["Physics", "Mathematics"],
        "description": (
            "Study machines, manufacturing, mechanics "
            "and product design."
        )
    },
    {
        "name": "UI/UX and Digital Design",
        "career": "UI/UX Designer",
        "interests": ["Design", "Creativity"],
        "subjects": ["English", "Mathematics"],
        "description": (
            "Design accessible, attractive and user-friendly "
            "websites and applications."
        )
    },
    {
        "name": "Business Analytics",
        "career": "Business Analyst",
        "interests": ["Business", "Programming", "Problem Solving"],
        "subjects": ["Mathematics", "English"],
        "description": (
            "Use business knowledge and data to support "
            "better decisions."
        )
    },
    {
        "name": "Biotechnology",
        "career": "Biotechnology Researcher",
        "interests": ["Healthcare", "Research"],
        "subjects": ["Biology", "Chemistry"],
        "description": (
            "Explore biological systems, biotechnology "
            "and scientific research."
        )
    },
    {
        "name": "Biomedical Science",
        "career": "Biomedical Science Professional",
        "interests": ["Healthcare", "Research"],
        "subjects": ["Biology", "Chemistry"],
        "description": (
            "Study human biology, health science "
            "and biomedical applications."
        )
    }
]

# NEW: add more courses (arts, commerce, medicine, law, etc.)
COURSES.extend(EXTRA_COURSES)


# ==========================================
# RECOMMENDATION ALGORITHM
# ==========================================

def recommend_courses(selected_interests, marks):
    results = []

    for course in COURSES:

        # Find the student's matching interests
        matched = set(selected_interests).intersection(
            course["interests"]
        )

        # Skip courses with no interest match
        if not matched:
            continue

        interest_score = (
            len(matched) / len(course["interests"])
        ) * 100

        # Calculate average marks in relevant subjects
        academic_score = sum(
            marks[subject]
            for subject in course["subjects"]
        ) / len(course["subjects"])

        # Calculate weighted compatibility score
        total_score = (
            0.65 * interest_score
            + 0.35 * academic_score
        )

        results.append({
            "course": course["name"],
            "career": course["career"],
            "description": course["description"],
            "subjects": course["subjects"],
            "matched_interests": sorted(matched),
            "interest_score": interest_score,
            "academic_score": academic_score,
            "total_score": total_score
        })

    # Highest score first
    results.sort(
        key=lambda item: item["total_score"],
        reverse=True
    )

    return results


# ==========================================
# PAGE DESIGN
# ==========================================

st.title("🎓 Course & Career Recommender")

st.write(
    "Discover course and career options based on your "
    "interests and academic performance."
)

st.info(
    "This application provides preliminary guidance, "
    "not guaranteed admission or career success."
)

st.divider()

# NEW: stream information for students who are just starting
show_stream_guide()

# ==========================================
# STUDENT INPUT FORM
# ==========================================

st.header("1. Student Profile")

with st.form("student_form"):

    name = st.text_input(
        "Student name (optional)",
        placeholder="Enter your name"
    )

    st.subheader("2. Academic Marks")

    st.caption("Enter marks as percentages from 0 to 100.")

    col1, col2 = st.columns(2)

    with col1:
        mathematics = st.number_input(
            "Mathematics (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            step=1.0
        )

        physics = st.number_input(
            "Physics (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            step=1.0
        )

        chemistry = st.number_input(
            "Chemistry (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            step=1.0
        )

    with col2:
        biology = st.number_input(
            "Biology (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            step=1.0
        )

        english = st.number_input(
            "English (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            step=1.0
        )

        # NEW: needed for arts / humanities courses
        social_science = st.number_input(
            "Social Science (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0,
            step=1.0
        )

    st.subheader("3. Your Interests")

    interests = st.multiselect(
        "Select all interests that apply",
        options=[
            "Programming",
            "Problem Solving",
            "Electronics",
            "Design",
            "Creativity",
            "Business",
            "Healthcare",
            "Research"
        ] + EXTRA_INTERESTS,  # NEW: more interest options
        default=["Programming", "Problem Solving"]
    )

    # NEW: hobbies and activities (for students with no formal knowledge)
    st.subheader("4. Hobbies & Activities (optional)")

    st.caption(
        "Taken part in something, even once? Select it. "
        "Example: you may know nothing about art but joined a drawing "
        "competition. We will suggest fields you can explore."
    )

    activities = st.multiselect(
        "Things you have done or enjoy",
        options=list(ACTIVITIES.keys())
    )

    submitted = st.form_submit_button(
        "Find My Recommendations",
        type="primary",
        use_container_width=True
    )


# ==========================================
# RESULTS DASHBOARD
# ==========================================

if submitted:

    # NEW: add interests inferred from hobbies / activities
    all_interests = list(dict.fromkeys(
        interests + get_activity_interests(activities)
    ))

    if not all_interests:
        st.warning(
            "Please select at least one interest."
        )

    else:
        marks = {
            "Mathematics": mathematics,
            "Physics": physics,
            "Chemistry": chemistry,
            "Biology": biology,
            "English": english,
            "Social Science": social_science  # NEW
        }

        results = recommend_courses(all_interests, marks)

        student_name = name.strip() or "Student"

        st.divider()
        st.header(f"Recommendations for {student_name}")

        if not results:
            st.warning(
                "No matching courses found. "
                "Try selecting other interests."
            )

        else:
            top_results = results[:3]

            st.success(
                f"Found {len(results)} matching course options."
            )

            st.subheader("Your Top 3 Recommendations")

            columns = st.columns(len(top_results))

            for rank, (column, result) in enumerate(
                zip(columns, top_results),
                start=1
            ):
                with column:
                    st.markdown(f"### #{rank}")

                    st.markdown(f"**{result['course']}**")

                    st.metric(
                        "Compatibility score",
                        f"{result['total_score']:.1f}/100"
                    )

                    st.progress(
                        int(round(result["total_score"]))
                    )

                    st.caption(
                        f"Career: {result['career']}"
                    )

            st.subheader("Why These Courses?")

            for rank, result in enumerate(
                top_results,
                start=1
            ):
                with st.expander(
                    f"{rank}. {result['course']}",
                    expanded=(rank == 1)
                ):
                    st.write(result["description"])

                    st.write(
                        "**Potential career:**",
                        result["career"]
                    )

                    st.write(
                        "**Relevant subjects:**",
                        ", ".join(result["subjects"])
                    )

                    st.write(
                        "**Matching interests:**",
                        ", ".join(result["matched_interests"])
                    )

                    st.write(
                        f"**Interest match:** "
                        f"{result['interest_score']:.1f}%"
                    )

                    st.write(
                        f"**Academic score:** "
                        f"{result['academic_score']:.1f}%"
                    )

            # NEW: what the student's hobbies reveal
            show_activity_insights(activities)

            # NEW: roadmap for each recommended course
            show_roadmaps(top_results)

            st.caption(
                "Scores are illustrative compatibility rankings, "
                "not validated aptitude measurements. "
                "Check actual admission requirements separately."
            )

st.divider()

st.caption(
    "Course & Career Recommender | Python + Streamlit"
)
