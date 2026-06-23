import streamlit as st
from PyPDF2 import PdfReader
from google import genai

client = genai.Client(api_key="YOUR_API_KEY")

st.title("AI Resume Analyzer1")

uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])

if uploaded_file:

    if st.button("Analyze Resume"):

        reader = PdfReader(uploaded_file)

        text = ""
        for page in reader.pages:
            text += page.extract_text()

        with st.spinner("Analyzing Resume..."):

            try:
                response = client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=f"""
                    Analyze this resume and provide:

                    1. ATS Score /100
                    2. Technical Skills
                    3. Missing Skills
                    4. Strengths
                    5. Weaknesses
                    6. Suggestions
                    7. Recommended Job Roles

                    Resume:
                    {text}
                    """
                )

                st.success("Analysis Completed!")
                st.write(response.text)

                st.download_button(
                    "Download Report",
                    response.text,
                    file_name="ATS_Report.txt"
                )

            except Exception as e:
                st.error(f"Error: {e}")
                st.info("Gemini server is busy. Please try again after a few minutes.")