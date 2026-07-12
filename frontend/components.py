import streamlit as st


def display_serp_results(results):

    st.subheader("📌 Google Search Results")

    for item in results:

        st.markdown(
            f"""
            ### {item.get('position')}. {item.get('title')}

            🔗 {item.get('link')}

            {item.get('snippet')}

            ---
            """
        )


def display_questions(questions):

    st.subheader("❓ People Also Ask")

    if not questions:
        st.write("No questions found.")

    for q in questions:

        st.write(
            "• " + q.get("question", "")
        )


def display_related_searches(searches):

    st.subheader("🔍 Related Searches")

    if not searches:
        st.write("No related searches found.")

    for item in searches:

        st.write(
            "• " + item
        )