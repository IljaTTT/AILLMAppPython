from openai import OpenAI


API_KEY = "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"
BASE_URL = "https://openrouter.ai/api/v1"
MODEL_NAME = "nvidia/nemotron-3-nano-30b-a3b:free"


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
    temperature=0.7
)

print(chat_completion.choices[0].message.content)
