import os
import time
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field
from time import sleep

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

#step 1
knowledge_base={
    "age": "The age of praytush is 38",
    "net worth" : "The net worth of his is 2000 rs"
}
#step 2
def rerieve_info(question):
    question=question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "net worth" in question:
        return knowledge_base["net worth"]
    else:
        return None

def ask_llm(question):
    context = rerieve_info(question)
    
    sys_prompt=f"""answer in one line only , Answer only based on this context , do not hallucinate . Context: {context}"""
    system_message={
        "role":"system",
        "content":sys_prompt
    }
    message={
        "role":"user",
        "content": question
    }
    messages=[system_message,message]
    response=client.chat.completions.create(model=model,messages=messages)
    answer=response.choices[0].message.content
    return answer

question = "do you know praytush brand"
print(ask_llm(question))