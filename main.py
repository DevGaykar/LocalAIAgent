from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriver

model = OllamaLLM(model="llama3.2:3b")

template = """
You are an expert in answering questions related to pizza

Here are some relevent reviews : {reviews}

Here is the question you need to solve: {question}
"""

prompt = ChatPromptTemplate.from_template(template)

chain = prompt | model

while True:
    print("\n\n-----------------------------------------")
    question = input("Ask the questions (q to exit): ")
    print("\n\n")
    if question == 'q':
        break

    reviews = retriver.invoke(question)
    result = chain.invoke({"reviews" : reviews, "question": question})
    print(result)