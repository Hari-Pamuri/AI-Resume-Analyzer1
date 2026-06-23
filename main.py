from google import genai
from PyPDF2 import PdfReader

client = genai.Client(api_key="YOUR_API_KEY")

reader = PdfReader("Hari_Pamuri_ATS_Duplicate.pdf")

text = ""
for page in reader.pages:
    text += page.extract_text()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"Analyze this resume and provide ATS score, skills and suggestions.\n{text}"
)

print(response.text)