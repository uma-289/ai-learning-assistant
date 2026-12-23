
"""The web page that the student sees."""

import uuid

import streamlit as st

from api_client import call


st.set_page_config(
    page_title="AI Learning Assistant",
    page_icon="📘",
    layout="wide"
)

# Keep important values while the browser tab stays open.
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
    st.session_state.messages = []
    st.session_state.upload_report = []
    st.session_state.study_result = ""

session_id = st.session_state.session_id


def show_sources(sources: list[dict]) -> None:
    if sources:
        with st.expander("Sources searched"):
            for source in sources:
                st.markdown(
                    f"**[{source['number']}] "
                    f"{source['document']}, page {source['page']}**"
                )
                st.caption(source["preview"] + "...")


# Get the list of uploaded documents.
try:
    documents = call(
        "GET", "/api/documents", session_id
    )["documents"]

except RuntimeError as error:
    st.error(str(error))
    st.button("Try again")
    st.stop()


# Sidebar: document management and settings.
with st.sidebar:
    st.header("Your documents")

    files = st.file_uploader(
        "Upload PDFs (max 10 MB each)",
        type="pdf",
        accept_multiple_files=True
    )

    if st.button(
        "Process PDFs",
        type="primary",
        disabled=not files
    ):
        payload = [
            ("files", (file.name, file.getvalue(), "application/pdf"))
            for file in files
        ]

        try:
            with st.spinner("Reading your PDFs..."):
                reply = call(
                    "POST",
                    "/api/documents",
                    session_id,
                    files=payload
                )

            st.session_state.upload_report = reply["results"]
            st.rerun()

        except RuntimeError as error:
            st.error(str(error))

    for item in st.session_state.upload_report:
        show = st.success if item["ok"] else st.error
        show(f"{item['name']}: {item['message']}")

    for name in documents:
        st.write("📄", name)

    style = st.selectbox(
        "Answer style",
        ["Simple", "Detailed", "Exam"]
    )

    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

    if st.button("Remove all documents"):
        try:
            call("DELETE", "/api/documents", session_id)

            st.session_state.upload_report = []
            st.session_state.messages = []
            st.session_state.study_result = ""

            st.rerun()

        except RuntimeError as error:
            st.error(str(error))


# Main page.
st.title("📘 AI Learning Assistant")

if not documents:
    st.info("Upload a PDF in the sidebar to begin.")
    st.stop()


chat_tab, study_tab = st.tabs(["Chat", "Study tools"])


# Chat interface.
with chat_tab:
    history_box = st.container(height=450)

    question = st.chat_input(
        "Ask about your documents",
        max_chars=1000
    )

    with history_box:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                show_sources(message.get("sources", []))

        if question and len(question.strip()) > 1:
            with st.chat_message("user"):
                st.markdown(question)

            history = [
                {
                    "role": message["role"],
                    "content": message["content"]
                }
                for message in st.session_state.messages[-6:]
            ]

            try:
                with st.spinner("Thinking..."):
                    reply = call(
                        "POST",
                        "/api/chat",
                        session_id,
                        json={
                            "question": question,
                            "history": history,
                            "style": style
                        }
                    )

                st.session_state.messages += [
                    {
                        "role": "user",
                        "content": question
                    },
                    {
                        "role": "assistant",
                        "content": reply["answer"],
                        "sources": reply["sources"]
                    }
                ]

                st.rerun()

            except RuntimeError as error:
                st.error(str(error))


# Study tools interface.
with study_tab:
    tools = {
        "Summary": "summary",
        "MCQs": "mcq",
        "Short questions": "short",
        "Revision notes": "notes",
        "Explain a topic": "explain"
    }

    label = st.selectbox("What do you need?", list(tools))
    document = st.selectbox("Document", documents)
    topic = st.text_input("Topic (needed only for Explain)")

    left, middle, right = st.columns(3)

    first_page = left.number_input("From page", 1, 80, 1)
    last_page = middle.number_input("To page", 1, 80, 10)
    count = right.number_input("Number of questions", 1, 15, 5)

    if st.button("Generate"):
        try:
            with st.spinner("Creating..."):
                reply = call(
                    "POST",
                    "/api/study",
                    session_id,
                    json={
                        "task": tools[label],
                        "document": document,
                        "topic": topic,
                        "count": count,
                        "first_page": first_page,
                        "last_page": last_page
                    }
                )

            st.session_state.study_result = reply["result"]

        except RuntimeError as error:
            st.error(str(error))

    if st.session_state.study_result:
        st.markdown(st.session_state.study_result)

        st.download_button(
            "Download as text",
            st.session_state.study_result,
            file_name="study_material.md"
        )
