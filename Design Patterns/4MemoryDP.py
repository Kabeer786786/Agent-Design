# type: ignore
from langchain_aws import ChatBedrockConverse
from langchain_community.chat_message_histories import SQLChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_core.output_parsers import StrOutputParser

llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.5,
    max_tokens=500,
)

db_path = "chat_memory.sqlite"


def get_session_history(session_id: str):
    return SQLChatMessageHistory(
        session_id=session_id,
        connection=f"sqlite:///{db_path}",
    )


system_prompt = "You are a helpful assistant that takes notes. Remember the notes you have taken in this session and provide a summary of the notes when asked."

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("placeholder", "{history}"),
        ("human", "{input}"),
    ]
)

chain = prompt_template | llm | StrOutputParser()

memory_agent = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history",
)

while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    response = memory_agent.invoke(
        {"input": user_input}, config={"configurable": {"session_id": "session_1"}}
    )
    print(f"Assistant: {response}")

for msg in get_session_history("session_1").messages:
    print(f"\n{msg.type}: {msg.content}")
