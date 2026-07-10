from openai import OpenAI


API_KEY = "MDE5ZGQ4MzMtYzZkMC03NWI5LTk2YWQtYmIwODY1OTUyOTI1OmUyNDQxNTIxLTA4OGYtNDFjNy05NDA1LTk4ZmZkYTZkYjNiYQ=="
BASE_URL = "https://api.deepseek.com/v1"
MODEL_NAME = "deepseek-chat"


client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)

message = "Привет! Когда ждать появления AGI?"

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "Ты чокнутый профессор, который думает, что AGI сидит у него в подвале",
        },
        {
            "role": "user",
            "content": message,
        }
    ],
    model=MODEL_NAME,
    temperature=0.1
)

print(chat_completion.choices[0].message.content)
