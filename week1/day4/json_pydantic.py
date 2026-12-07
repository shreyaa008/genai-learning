import os
import json
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API error")
client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"
role = "user"
class Ticket(BaseModel):
    name : str
    email : str
    issue: str
schema = Ticket.model_json_schema()
response_format={
    "type": "json_object"
}
system_prompt = f'''
return output in json format matching this schema 
{schema}
'''

message_system={
    "role": "system",
    "content": system_prompt
}
text="Hello My name is Shreya , i purchased an iphone and it stopped working , my email is xyz@gmail.com from delhi "
content = f''' 
this is a customer ticket , please extract personal info from this  And give me json output
{text}
'''
# content = "Do you know Virat Kohli?"
message = {
    "role" : role,
    "content":content 
}
messages = [message_system,message]
response= client.chat.completions.create(model=model , messages=messages, response_format=response_format)
# print(response)
answer = response.choices[0].message.content
# print(answer)


raw_json = answer 
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)
print(ticket.name)
print(ticket.issue)
print(ticket.email)