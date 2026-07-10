from pydantic import BaseModel, Field
from langchain_deepseek import ChatDeepSeek
import os
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

# ========== ВСТАВЬТЕ ВАШ API КЛЮЧ ЗДЕСЬ ==========
# ================================================
# Инициализация через OpenRouter
llm = ChatOpenAI(
    base_url="https://openrouter.ai/api/v1",
    model="deepseek/deepseek-chat",  # или "deepseek/deepseek-coder"
    temperature=0,
    api_key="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",
    default_headers={
        "HTTP-Referer": "http://localhost:3000",  # Для идентификации приложения
        "X-Title": "My AI App",  # Название вашего приложения
    }
)


class Person(BaseModel):
    firstname: str = Field(description="firstname of hero")
    lastname: str = Field(description="lastname of hero")
    age: int = Field(description="age of hero")


messages = [
    ("system", "Handle the user query"),
    ("human", "Генрих Смит был восемнацдцателетним юношей, мечтающим уехать в город")
]


prepared_llm = llm.with_structured_output(Person)
answer = prepared_llm.invoke(messages)
print(answer)
