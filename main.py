from google import genai
import os
from dotenv import load_dotenv
from PyPDF2 import PdfReader

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


reader = PdfReader("sample.pdf")
pdf_text = ""

for page in reader.pages:
    text = page.extract_text()
    if text:
        pdf_text += text


user_question = input("Enter your question about the PDF: ")

prompt = f"""
Here is the content of a PDF document:

{pdf_text}

Question:
{user_question}"""

response = client.models.generate_content(
    model="models/gemini-flash-latest",
    contents=prompt
)
answer=response.text.replace("**","")
print("\nAnswer from Gemini:")
print(answer)