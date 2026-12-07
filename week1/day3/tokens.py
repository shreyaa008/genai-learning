import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API error")
client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"
role = "user"
content1="hi!"
content2="explain about time travel"
content3="write essay on ml in 300 words"
contents=[content1,content2,content3]
for content in contents:
    message={
        "role" : role,
        "content":content 
    }
    messages=[message]
    response= client.chat.completions.create(model=model , messages=messages,max_tokens=50)
    usage = response.usage
    print(f"Prompt:  {content} -->your tokens: {usage.prompt_tokens} completion_tokens: {usage.completion_tokens}")
