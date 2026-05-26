from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content":"you are a senior , well experienced software developer, you should answer only coding related questions , if you got something other than coding questions you should simply say sorry i can help you with coding related questions only"},
        {"role": "user" , "content" : "help me explain a plus b whole square"}
    ]
)

print(response.choices[0].message.content)