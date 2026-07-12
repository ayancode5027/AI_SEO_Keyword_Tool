import streamlit as st
from api_client import analyze_keyword


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Fiesta SEO Keyword Intelligence Tool",
    page_icon="🔍",
    layout="centered"
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🔍 Fiesta SEO Keyword Intelligence Tool")

st.write(
    "Analyze any keyword and instantly view its Search Volume and Keyword Difficulty."
)

st.divider()

# --------------------------------------------------
# INPUT
# --------------------------------------------------

keyword = st.text_input(
    "Enter Keyword",
    placeholder="Example: best bicycles"
)

# --------------------------------------------------
# BUTTON
# --------------------------------------------------

if st.button("🚀 Analyze"):

    if not keyword.strip():

        st.warning("Please enter a keyword.")

    else:

        with st.spinner("Analyzing keyword..."):

            data = analyze_keyword(keyword)

        st.success("Analysis Complete")

        st.divider()

        # --------------------------------------------------
        # KEYWORD
        # --------------------------------------------------

        st.subheader("🔑 Keyword")

        st.write(data["keyword"])

        st.divider()

        # --------------------------------------------------
        # METRICS
        # --------------------------------------------------

        col1, col2 = st.columns(2)

        # -------- Search Volume --------

        with col1:

            volume_data = data.get("search_volume", {})

            volume = volume_data.get("volume")

            provider = volume_data.get("provider", "")

            if isinstance(volume, int):

                display_volume = f"{volume:,}"

            else:

                display_volume = "Not Available"

            st.metric(
                "📈 Search Volume",
                display_volume
            )

            if provider:

                st.caption(f"Source: {provider}")

        # -------- Keyword Difficulty --------

        with col2:

            kd = data["keyword_difficulty"]["score"]

            label = data["keyword_difficulty"]["label"]

            st.metric(
                "🎯 Keyword Difficulty",
                f"{kd}/100"
            )

        st.divider()

        # --------------------------------------------------
        # DIFFICULTY BADGE
        # --------------------------------------------------

        st.subheader("Difficulty")

        if kd <= 20:
            color = "#28a745"
            text = "Very Easy"

        elif kd <= 40:
            color = "#17a2b8"
            text = "Easy"

        elif kd <= 60:
            color = "#ffc107"
            text = "Medium"

        elif kd <= 80:
            color = "#fd7e14"
            text = "Hard"

        else:
            color = "#dc3545"
            text = "Very Hard"

        st.markdown(
            f"""
            <div style="
                background:{color};
                color:white;
                padding:15px;
                border-radius:12px;
                text-align:center;
                font-size:24px;
                font-weight:bold;
                margin-top:10px;
                margin-bottom:15px;">
                {text}
            </div>
            """,
            unsafe_allow_html=True
        )

        # --------------------------------------------------
        # PROGRESS BAR
        # --------------------------------------------------

        st.progress(kd / 100)