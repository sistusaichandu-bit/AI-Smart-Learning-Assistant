import google.generativeai as genai

genai.configure(api_key="GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-3.8-flash")

response = model.generate_content("Hello")

print(response.text)