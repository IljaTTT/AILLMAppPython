from typing import Union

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
    model="GigaChat-Pro"
)


class QuadraticEquationSolution(BaseModel):
    full_quadratic_equation: str = Field(description="Полное квадратное уравнение вида a * x² + b * x + c = 0 ")
    a: float | int = Field(description="Коэффициент при x²")
    b: float | int = Field(description="Коэффициент при x")
    c: float | int = Field(description="Свободный член")
    full_discriminant_calculation: str = Field(description='Дискриминант D вычисляется по формуле: D = b * b - 4 * a * c')
    D: float | int = Field(description="Значение вычисленного дискриминанта D")
    full_x1_calculation: str = Field(description='x1 вычисляется по формуле: x1 = (-b + sqrt(D)) / (2 * a) ')
    full_x2_calculation: str = Field(description='x2 вычисляется по формуле: x1 = (-b - sqrt(D)) / (2 * a) ')
    x1: float | int | str = Field(description="Значение вычисленного x1 (Результат может быть со знаком √ если из D не извлекается целый корень)")
    x2: float | int | str = Field(description="Значение вычисленного x2 (Результат может быть со знаком √ если из D не извлекается целый корень)")



parser = PydanticOutputParser(pydantic_object=QuadraticEquationSolution)

messages = [
    ("system", "Handle the user query.\n{format_instructions}"),
    ("human", "{user_query}")
]
prompt_template = ChatPromptTemplate(messages)
prompt_value = prompt_template.invoke(
    {
        "format_instructions": parser.get_format_instructions(),
        "user_query": "2 * x² + 3 * x - 14  = 0"
    }
)
answer = llm.invoke(prompt_value.to_messages())
print(parser.invoke(answer))
