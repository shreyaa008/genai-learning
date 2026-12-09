import os
import time
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

def llm_ans(prompt):
    message={
        "role":"user",
        "content": prompt
    }
    messages=[message]
    response = client.chat.completions.create(model=model,messages=messages)
    ans=response.choices[0].message.content
    return ans
bad_prompt='''
#ROLE:
You are a support assistant at a mobile/laptop company
#TAsk
You have to classify the issue in a category
#CONSTRAINT
You have to classify the issue into one of the three categories namely billing , technical , return 
#OUTPUT FORMAT
your answer should be in one word only . the one word should be one of the categories given in constraints
#Example
For instance  if a user complains says he want a refund then category is return
#FALLBACK
If the issue is unrelated to any of the categories mentioned in constraints , then answer should be OTHER
This is a user complaint
My girlfriend is not talking to me 
'''
print(llm_ans(bad_prompt))
    