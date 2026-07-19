import streamlit as st

from src.generator import (
    compile_quiz_data
)

from src.database import (
    setup_and_populate_db
)


st.set_page_config(
    page_title="Sports Quiz Agent",
    page_icon="🏆"
)


@st.cache_resource
def prepare_database():

    setup_and_populate_db()


prepare_database()


st.title(
    "🏆 AI Sports Quiz Generator"
)

st.write(
    "Generate fact-based sports quizzes "
    "using AI, local knowledge and live web search."
)


st.sidebar.header(
    "Quiz Settings"
)


sport_choice = st.sidebar.selectbox(

    "Select Sport",

    [
        "Cricket",
        "Football",
        "Badminton"
    ]

)


difficulty = st.sidebar.selectbox(

    "Select Difficulty",

    [
        "Easy",
        "Medium",
        "Hard"
    ]

)


if "quiz_output" not in st.session_state:

    st.session_state.quiz_output = None

    st.session_state.quiz_context = None


if st.sidebar.button(
    "Generate Fresh Quiz"
):

    with st.spinner(
        "Searching facts and generating quiz..."
    ):

        try:

            quiz_text, context = (
                compile_quiz_data(
                    sport_choice,
                    difficulty
                )
            )

            st.session_state.quiz_output = (
                quiz_text
            )

            st.session_state.quiz_context = (
                context
            )

            st.success(
                "Quiz generated successfully!"
            )

        except Exception as error:

            st.error(
                f"Error: {error}"
            )


if st.session_state.quiz_output:

    st.subheader(
        f"{sport_choice} Quiz - {difficulty}"
    )

    st.text_area(

        "Generated Quiz",

        value=(
            st.session_state.quiz_output
        ),

        height=500

    )

    with st.expander(
        "🔍 View RAG Context"
    ):

        st.code(
            st.session_state.quiz_context
        )