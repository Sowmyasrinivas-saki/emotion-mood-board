import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def generate_poem(emotion):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # ← Changed
        messages=[
            {
                "role": "user",
                "content": f"Write a short 4-line poem that captures the feeling of being {emotion}. Make it vivid, not generic."
            }
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    poem = generate_poem("Happy")
    print(poem)