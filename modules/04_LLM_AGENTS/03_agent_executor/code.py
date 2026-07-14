import os
import time
from typing import Any, Dict
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import BaseTool
from langchain_gigachat.chat_models import GigaChat
from modules.creds import authorization_key

os.environ["GIGACHAT_CREDENTIALS"] = authorization_key

llm = GigaChat(
    temperature=0,
    verify_ssl_certs=False,
    timeout=6000,
    model="GigaChat-2"
)

ORDERS_STATUSES_DATA = {
    "a42": "Доставляется",
    "b61": "Выполнен",
    "k37": "Обрабатывается",
}

# ---- Создаём инструменты через BaseTool с полем extras ----
class GetOrderStatusTool(BaseTool):
    name: str = "get_order_status"
    description: str = "Get status of order by order identifier"
    extras: Dict[str, Any] = {}  # явно добавляем поле, чтобы избежать ошибки

    def _run(self, order_id: str) -> str:
        time.sleep(2)
        return ORDERS_STATUSES_DATA.get(order_id, f"Не существует заказа с order_id={order_id}")

    async def _arun(self, order_id: str) -> str:
        return self._run(order_id)


class CancelOrderTool(BaseTool):
    name: str = "cancel_order"
    description: str = "Cancel the order by order identifier"
    extras: Dict[str, Any] = {}

    def _run(self, order_id: str) -> str:
        time.sleep(2)
        if order_id not in ORDERS_STATUSES_DATA:
            return f"Такой заказ не существует"
        if ORDERS_STATUSES_DATA[order_id] != "Отменен":
            ORDERS_STATUSES_DATA[order_id] = "Отменен"
            return "Заказ успешно отменен"
        return "Заказ уже отменен"

    async def _arun(self, order_id: str) -> str:
        return self._run(order_id)


tools = [GetOrderStatusTool(), CancelOrderTool()]

# Промпт для tool calling (стандартный, без лишнего)
prompt = ChatPromptTemplate.from_messages([
    ("system", "Твоя задача отвечать на вопросы клиентов об их заказах, используя вызов инструментов. Отвечай пользователю подробно и вежливо."),
    ("placeholder", "{chat_history}"),
    ("human", "{input}"),
    MessagesPlaceholder("agent_scratchpad"),
])

agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

result = agent_executor.invoke({"input": "Отмени заказ k37"})
print(result["output"])
