from openai import OpenAI
import db

# Configure OpenAI client to use OpenRouter
client = OpenAI(
    api_key=db.openrouter_api_key,
    base_url=db.openrouter_base_url
)

def send_request(query):
    try:
        completion = client.chat.completions.create(
            model=db.model_name,
            messages=[
                {
                    "role": "user",
                    "content": query
                }
            ]
        )
        return completion.choices[0].message.content
    except Exception as e:
        print(f"Error in AI request: {e}")
        return "Sorry, I couldn't process your request at the moment."