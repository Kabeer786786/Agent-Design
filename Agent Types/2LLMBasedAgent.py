# type: ignore
from langchain_aws import ChatBedrockConverse
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.5,
    max_tokens=500,
)

prompt = PromptTemplate(
    input_variables=["student_info"],
    template="""
    You are a Scholarship evaluator.
    Rules:
    - age >= 20
    - marks >= 85
    - participates in any extra curricular activities
    Student Info = {student_info}
    Evaluate eligibility clearly as Eligible or Not Eligible based on the rules and explain the reasoning
""",
)

llm_chain = prompt | llm | StrOutputParser()

student_info = input("Enter the Student Info: ")
print(llm_chain.invoke({"student_info": student_info}))
