# type: ignore
from langchain_aws import ChatBedrockConverse
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import requests
from bs4 import BeautifulSoup

llm = ChatBedrockConverse(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.5,
    max_tokens=500,
)

url = input("Enter the URL: ")
if not url:
    url = "https://www.bbc.com/sport/cricket/articles/crl4kz9z7rxo"
html = requests.get(url).text
soup = BeautifulSoup(html, "html.parser")
article_text = " ".join([p.get_text() for p in soup.find_all("p")[:8]])

summary_prompt = PromptTemplate.from_template("""
    Summarize the following text in 5 concise sentences 

    {article}
""")

summarizer = summary_prompt | llm | StrOutputParser()

summary = summarizer.invoke({"article": article_text})

print("=== Original Response ===")
print(summary)

reflection_prompt = PromptTemplate.from_template("""
    Here is a summary:
    {summary}
    Reflect on clarity, conciseness, and engagement. Improve it and provide just the concise summary.
""")

reflector = reflection_prompt | llm | StrOutputParser()

refined = reflector.invoke({"summary": summary})

print("\n=== Reflection Response ===")
print(refined)