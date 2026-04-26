from google import genai

client = genai.Client(vertexai=True)

prompt = "Explain AI in simple terms"

response = client.models.generate_content(
    model="gemini-pro",
    contents=prompt
)

print(response.text)