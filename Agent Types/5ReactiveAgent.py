# type: ignore
from langchain_aws import ChatBedrockConverse
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

knowledge_base = {
    "Mysore Palace": "The Palace of Mysore (also known as the Amba Vilas Palace) is a historical palace in the city of Mysore in Karnataka. Designed by the English Architect, Henry Irwin, the Mysore Palace dominates the skyline of Mysore.",
    "KRS": "Krishna Raja Sagara, also popularly known as KRS, is a lake and the dam that creates it. They are close to the settlement of Krishna Raja Sagara in the Indian State of Karnataka.",
    "Mysore Zoo": "Sri Chamarajendra Zoological Gardens, popularly known as ‘Mysuru Zoo’, is one of the oldest zoos of the country established by his highness, the erstwhile ruler of Mysuru Sri Chamarajendra Wadiyar Bahadur. Mysuru Zoo is known for its meticulous planning, cleanliness, conservation breeding of endangered species, housing exotic animals from around the globe and recreation of natural habitat for captive animals.",
}

def lookup_knowledge(question: str):
    for key, value in knowledge_base.items():
        if key.lower() in question.lower():
            return value
    return "I dont have specific information about the topic"

llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.5,
    max_tokens=500,
)

prompt = PromptTemplate(
    input_variables=["context","question"],
    template="""
        You are an helpful agent, use the given context only to answer the question.
        If answer not found in the context just respond Info not Available.
        Context : {context}
        Question: {question}
"""
)

reactive_agent = (
    RunnableLambda(lambda x: {
        "context": lookup_knowledge(x),
        "question": x
    })
    | prompt
    | llm
    | StrOutputParser()
)

question = input("Type any question: ")
response = reactive_agent.invoke(question)
print(response)