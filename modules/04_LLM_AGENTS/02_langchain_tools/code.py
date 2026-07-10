import time
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from langchain_gigachat.chat_models import GigaChat
import os, random, string
from dotenv import find_dotenv, load_dotenv
from sqlalchemy.util import OrderedDict

load_dotenv(find_dotenv())

if "GIGACHAT_CREDENTIALS" not in os.environ:
    os.environ["GIGACHAT_CREDENTIALS"] = 'MDE5ZGQ4MzMtYzZkMC03NWI5LTk2YWQtYmIwODY1OTUyOTI1OjhiOTk4ZDlmLTk3YjYtNDcyMy1hODYyLWQxZTUwYjFiNzFiOQ=='


llm = GigaChat(
    temperature=0,
    verify_ssl_certs=False,
    timeout=6000,
    model="GigaChat-2"
)

SUCCESS_ADD_ITEM_MESSAGE = 'Товар {item_id} успешно добавлен к заказу {order_id}'
ERROR_NO_ORDER_MESSAGE = 'Заказ {order_id} не найден'
SUCCESS_REMOVE_ITEM_MESSAGE = 'Товар {item_id} успешно удален из заказа {order_id}'
ERROR_NO_ITEM_IN_ORDER_MESSAGE = 'Товар {item_id} не найден в заказе {order_id}'

ORDERS_STATUSES_DATA = {
    "a42": "Доставляется",
    "b61": "Выполнен",
    "k37": "Отменен",
}

ORDERS_DATA = OrderedDict({
    "a42": ['Телевизор'],
    "b61": ['Радио', 'Печка'],
    "k37": [],
})


@tool
def get_order_status(order_id: str = Field(description="Identifier of order")) -> str:
    """Получение статуса заказа по идентификатору заказа"""
    return ORDERS_STATUSES_DATA.get(order_id, f"Не существует заказа с order_id={order_id}")


@tool
def create_order() -> str:
    """Создание нового пустого заказа"""
    characters = string.ascii_lowercase
    while True:
        order_id = ''.join(random.choices(characters, k=10))
        if order_id not in ORDERS_STATUSES_DATA:
            ORDERS_STATUSES_DATA[order_id] = 'Создан'
            ORDERS_DATA[order_id] = []
            return order_id

@tool
def add_item_to_order(order_id: str = Field(description="Identifier of order"),
                      item_id: str = Field(description="Identifier of item"),) -> str:
    '''Добавление товара в заказ'''
    if order_id not in ORDERS_STATUSES_DATA:
        return ERROR_NO_ORDER_MESSAGE.format(order_id=order_id)
    else:
        ORDERS_DATA[order_id].append(item_id)
        return SUCCESS_ADD_ITEM_MESSAGE.format(item_id=item_id, order_id=order_id)

@tool
def renmove_item_to_order(order_id: str = Field(description="Identifier of order"),
                      item_id: str = Field(description="Identifier of item"),) -> str:
    '''Удаление товара из заказа'''
    if order_id not in ORDERS_STATUSES_DATA:
        return ERROR_NO_ORDER_MESSAGE.format(order_id=order_id)
    else:
        ORDERS_DATA[order_id].remove(item_id)
        return SUCCESS_REMOVE_ITEM_MESSAGE.format(item_id=item_id, order_id=order_id)

@tool
def get_order_items(order_id: str = Field(description="Identifier of order"),) -> str:
    '''Получение товаров из заказа'''
    if order_id not in ORDERS_STATUSES_DATA:
        return []
    else:
        return ORDERS_DATA[order_id]
@tool
def get_orders():
    '''Получает список всех заказов'''
    return ', '.join(list(ORDERS_DATA.keys()))

llm_with_tools = llm.bind_tools([get_order_status, create_order, add_item_to_order,
                                 renmove_item_to_order, get_order_items, get_orders])

messages = [
    SystemMessage(content="Ты помощник в доставке еды, отвечай максимально коротко, старайся использовать tool"),
    HumanMessage(content="Создай новый пустой заказ!"),
    HumanMessage(content="Создай новый пустой заказ"),
    HumanMessage(content="Добавь ноутбук в заказ a42"),

]
ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)

for tool_call in ai_message.tool_calls:
    if tool_call["name"] == get_order_status.name:
        tool_message = get_order_status.invoke(tool_call)
        messages.append(tool_message)
    elif tool_call["name"] == create_order.name:
        tool_message = create_order.invoke(tool_call)
        messages.append(tool_message)
    elif tool_call["name"] == add_item_to_order.name:
        tool_message = add_item_to_order.invoke(tool_call)
        messages.append(tool_message)
    elif tool_call["name"] == get_order_items.name:
        tool_message = get_order_items.invoke(tool_call)
        messages.append(tool_message)
    elif tool_call["name"] == renmove_item_to_order.name:
        tool_message = renmove_item_to_order.invoke(tool_call)
        messages.append(tool_message)
    elif tool_call["name"] == get_orders.name:
        tool_message = get_orders.invoke(tool_call)
        messages.append(tool_message)


time.sleep(2)
ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)



print(ai_message.content)
for messge in messages:
    print(messge)
print(ORDERS_STATUSES_DATA)
