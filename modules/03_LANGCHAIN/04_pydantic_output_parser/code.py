from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from langchain_gigachat.chat_models import GigaChat
import getpass
import os
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

if "GIGACHAT_CREDENTIALS" not in os.environ:
    os.environ["GIGACHAT_CREDENTIALS"] = 'MDE5ZGQ4MzMtYzZkMC03NWI5LTk2YWQtYmIwODY1OTUyOTI1OjQ4NjhlODZjLWUzYzYtNDMxMS1iYzhhLThjMzM2M2VmMWNlMw=='#getpass.getpass("Credentials от GigaChat")


llm = GigaChat(
    temperature=0,
    verify_ssl_certs=False,
    timeout=6000,
    model="GigaChat-2"
)


class Person(BaseModel):
    firstName: str = Field(description="Имя героя")
    lastName: str = Field(description="Фамилия героя")
    age: int = Field(description="Возраст героя в годах. (восемнацдцателетним -> 18)")
    dream: str = Field(description="Мечта или желание героя", default="Не указано")


parser = PydanticOutputParser(pydantic_object=Person)

messages = [
    ("system", "Handle the user query.\n{format_instructions}"),
    ("human", "{user_query}")
]
prompt_template = ChatPromptTemplate(messages)
prompt_value = prompt_template.invoke(
    {
        "format_instructions": parser.get_format_instructions(),
        "user_query": "Генрих Смит был восемнацдцателетним юношей, мечтающим уехать в город"
    }
)
answer = llm.invoke(prompt_value.to_messages())
print(parser.invoke(answer))
