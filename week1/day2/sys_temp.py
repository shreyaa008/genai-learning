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
# content = "i love you"
content = "suggest a name for my food company"
message_system={
    "role": "system",
    "content": "You are a brand manager, who suggest name for my food company . name should be one word , suggest only 1 word"
}
message = {
    "role" : role,
    "content":content 
}
messages = [message_system,message]
# response= client.chat.completions.create(model=model , messages=messages)
response= client.chat.completions.create(model=model , messages=messages , temperature=2)
# print(response)
answer = response.choices[0].message.content
print(answer)