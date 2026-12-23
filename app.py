import streamlit as st

from code_reviewer import review_code

st.set_page_config(
    page_title="AI Code Review Assistant",
    page_icon="💻",
    layout="wide"
)

st.title("💻 AI-Powered Code Review Assistant")

st.write(
    "Analyze your source code using AI and "
    "receive suggestions for improving it."
)

language = st.selectbox(
    "Select Programming Language",
    [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "HTML",
        "CSS",
        "SQL"
    ]
)

code = st.text_area(
    "Enter Your Source Code",
    height=300,
    placeholder="Paste your code here..."
)

uploaded_file = st.file_uploader(
    "Or Upload a Code File",
    type=[
        "py", "java", "c", "cpp",
        "js", "html", "css", "sql", "txt"
    ]
)

if uploaded_file is not None:
    try:
        code = uploaded_file.getvalue().decode("utf-8")
        st.success("File uploaded successfully!")
    except UnicodeDecodeError:
        st.error("Please upload a UTF-8 encoded text file.")
        code = ""

if st.button("🔍 Review Code"):

    if not code.strip():
        st.warning("Please enter or upload code.")

    elif len(code) > 20000:
        st.warning(
            "Code is too long. Please submit "
            "20,000 characters or fewer."
        )

    else:
        with st.spinner("Analyzing your code..."):

            try:
                result = review_code(code, language)

                st.subheader("📋 Code Review Report")

                st.markdown(result)

                st.download_button(
                    label="Download Review Report",
                    data=result,
                    file_name="code_review_report.md",
                    mime="text/markdown"
                )

            except Exception as e:
                st.error("Code review failed!")
                st.error(f"Error type: {type(e).__name__}")
                st.error(f"Error details: {str(e)}")