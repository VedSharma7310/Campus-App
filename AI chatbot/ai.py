from google import genai

client = genai.Client(api_key="Enter the API key here")

chat_text = """
Rohan: Hey, are you free tomorrow?
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=chat_text,
    config={
        "system_instruction":
        "You are Ved. Generate a short WhatsApp reply exactly as Ved would send."
    }
)

print(response.text)