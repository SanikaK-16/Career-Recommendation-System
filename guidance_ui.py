# ==========================================
# GUIDANCE UI (NEW)
# ------------------------------------------
# Small helper functions that draw the new
# sections. app.py just calls them.
# ==========================================

import streamlit as st

from guidance_data import (
    STREAMS,
    ACTIVITIES,
    ROADMAPS,
    ROADMAP_STEPS,
)


def get_activity_interests(selected_activities):
    """Turn selected hobbies/activities into interest keywords."""
    interests = []

    for activity in selected_activities:
        for interest in ACTIVITIES[activity]["interests"]:
            if interest not in interests:
                interests.append(interest)

    return interests


def show_stream_guide():
    """Information about each stream after Class 10."""
    with st.expander(
        "📖 New here? Learn about the streams first",
        expanded=False
    ):
        st.write(
            "After Class 10 you choose a stream. Here is what each one "
            "means, in simple words."
        )

        tabs = st.tabs(list(STREAMS.keys()))

        for tab, (stream_name, info) in zip(tabs, STREAMS.items()):
            with tab:
                st.markdown(f"#### {stream_name}")
                st.write(info["overview"])
                st.markdown(f"**📚 Subjects:** {info['subjects']}")
                st.markdown(f"**📝 Entrance exams:** {info['exams']}")
                st.markdown(f"**💼 Career examples:** {info['careers']}")
                st.markdown(f"**🙋 Good fit if:** {info['suits']}")

        st.caption(
            "Not sure which stream to pick? Fill the form below. The "
            "results will also tell you which stream suits each course."
        )


def show_activity_insights(selected_activities):
    """Explain what each hobby/activity says about the student."""
    if not selected_activities:
        return

    st.subheader("🌟 What Your Hobbies & Activities Say About You")

    st.caption(
        "You do not need any prior knowledge of these fields. "
        "Taking part in an activity is already a good starting signal."
    )

    for index, activity in enumerate(selected_activities):
        info = ACTIVITIES[activity]

        with st.expander(activity, expanded=(index == 0)):
            st.write(info["insight"])

            st.markdown("**Fields you can explore:**")

            for field_name, field_intro in info["fields"]:
                st.markdown(f"- **{field_name}:** {field_intro}")


def show_roadmaps(top_results):
    """Step-by-step roadmap for each recommended course."""
    st.subheader("🗺️ Your Roadmap: Where to Start")

    st.caption(
        "A step-by-step path for each recommended course, starting from "
        "Class 10."
    )

    tabs = st.tabs(
        [f"{rank}. {result['course']}"
         for rank, result in enumerate(top_results, start=1)]
    )

    for tab, result in zip(tabs, top_results):
        with tab:
            roadmap = ROADMAPS.get(result["course"])

            if roadmap is None:
                st.info("Roadmap coming soon for this course.")
                continue

            st.success(
                f"🎯 Stream to choose after Class 10: {roadmap['stream']}"
            )

            for number, (key, label) in enumerate(ROADMAP_STEPS, start=1):
                st.markdown(f"**Step {number}: {label}**")
                st.write(roadmap[key])

    st.caption(
        "Exam names, eligibility and rules can change. "
        "Always confirm on the official websites before you apply."
    )
