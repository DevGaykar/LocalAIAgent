from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

llm = ChatOllama(model="llama3.2")

messages = [
    SystemMessage(context="You are a helful Ai Friend."),
    HumanMessage(content="How are you")
]

response = llm.invoke(messages)
print(response.context)