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

JD="""
We are hiring a Backend Python Developer.
Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""

RESUME="""
Name: Rahul Sharma
Experience:
3 years as a Software Developer.
Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git
Projects:
Built a food delivery backend using
FastAPI and MySQL.
Deployed applications using Docker.
"""


def ask_llm(system_prompt,user_prompt):
    sys_msg={
        "role":"system",
        "content" : system_prompt
    }
    user_msg={
        "role": "user",
        "content" : user_prompt
    }
    messages = [sys_msg,user_msg]
    response = client.chat.completions.create(model=model,messages=messages)
    answer = response.choices[0].message.content
    return answer

def step1_res_extraction():
    # print("Step 1")
    system_prompt="""
    you are a proffesional assistant , extract the skills from the candidates resume provider.
    Only return the skills no other extraction , donot invent any skills by yourself
    """
    
    user_prompt=f"""
    Extract the skills from this resume
    {RESUME}
    """
    
    return ask_llm(system_prompt,user_prompt)

def step2_jd_extract():
    # print("Step 2 ")
    system_prompt="""
    you are a proffesional assistant , extract the skills from the JOB DESCRIPTION provider.
    Only return the skills no other extraction , donot invent any skills by yourself
    """
    user_prompt=f"""
    Extract the skills from this jd
    {JD}
    """
    return ask_llm(system_prompt,user_prompt)

def step3_match(candidate,jd):
    # print("Step 3")
    system_prompt="""
    You are a proffesional HR assistant , compare the skills of candidate and the skills required in jd and produce a final score between 1 and 100 , and also produce a final verdict wether the candidate is a good choice or not for the role 
    """
    user_prompt=f"""
    compare and the match the skills 
    JD:
    {JD}
    Candidate:
    {candidate}
    """
    return ask_llm(system_prompt,user_prompt)


candidate=step1_res_extraction()
sleep(2)
jd=step2_jd_extract()
sleep(2)
score=step3_match(candidate, jd)
print("Score is: ")
print(score)
    