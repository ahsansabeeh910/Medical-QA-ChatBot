import streamlit as st
from transformers import pipeline
import time

st.set_page_config(

    page_title="Medical QA Chatbot",

    page_icon="🩺",

    layout="wide",

    initial_sidebar_state="expanded"
)

st.markdown("""

<style>

.main {
    background-color: #0E1117;
}

.stTextInput>div>div>input {

    border-radius:12px;
}

.stTextArea textarea {

    border-radius:12px;
}

.answer-box {

    background:#1E293B;

    padding:20px;

    border-radius:15px;

    border-left:6px solid #00D4AA;

    margin-top:15px;
}

.big-font {

    font-size:40px;

    font-weight:bold;
}

.small {

    color:gray;
}

</style>

""", unsafe_allow_html=True)

@st.cache_resource
def load_model():

    return pipeline(

        "question-answering",

        model="./medical_model",

        tokenizer="./medical_model"
    )

qa = load_model()

with st.sidebar:

    st.title("🩺 Medical QA")

    st.markdown("---")

    st.write(
        """
        **Model:** BioBERT
        
        **Frontend:** Streamlit
        
        **Domain:** Medical QA
        """
    )

    st.markdown("---")

    st.warning(

        "Educational use only.\n\nConsult doctors for diagnosis."
    )

st.markdown(

    "<p class='big-font'>🩺 Medical Question Answering Chatbot</p>",

    unsafe_allow_html=True
)

st.markdown(

    "<p class='small'>Ask medical questions using contextual information.</p>",

    unsafe_allow_html=True
)

col1, col2 = st.columns([3,2])

with col1:

    question = st.text_input(

        "Enter Question",

        placeholder="What does glaucoma damage?"
    )

with col2:

    st.empty()

context = st.text_area(

    "Medical Context",

    placeholder="Paste medical information here...",

    height=220
)

if st.button(

    "🔍 Generate Answer",

    use_container_width=True
):

    question = question.strip()

    context = context.strip()

    if not question:

        st.error(
            "Please enter question"
        )

    elif not context:

        st.error(
            "Please enter context"
        )

    else:

        with st.spinner(

            "Analyzing medical information..."
        ):

            time.sleep(1)

            result = qa(

                question=question,

                context=context
            )

        st.markdown(

            "<div class='answer-box'>",

            unsafe_allow_html=True
        )

        st.subheader("Answer")

        st.success(

            result["answer"]
        )

        confidence = round(

            result["score"]*100,

            2
        )

        st.subheader(

            "Confidence"
        )

        st.progress(

            min(
                int(confidence),
                100
            )
        )

        st.write(

            f"{confidence}%"
        )

        st.markdown(

            "</div>",

            unsafe_allow_html=True
        )

        with st.expander(

            "View Context"
        ):

            st.write(
                context
            )

st.markdown("---")

st.caption(

    "Built using BioBERT + Streamlit"
)