from openai import OpenAI
from dotenv import load_dotenv
import requests
import json

load_dotenv()

client = OpenAI()


def get_weather(city: str):

    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(url)

    data = response.json()

    current = data["current_condition"][0]

    return {
        "city": city,
        "temperature": current["temp_C"],
        "humidity": current["humidity"],
        "description": current["weatherDesc"][0]["value"]
    }


def main():

    user_query = input("> ")

    # simple city extraction
    city = user_query.replace("weather in", "").strip()

    weather = get_weather(city)

    prompt = f"""
    User asked weather for {city}

    Weather Data:
    {json.dumps(weather, indent=2)}

    Explain this weather in a friendly way.
    """

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()

# from openai import OpenAI
# from dotenv import load_dotenv
# import requests
# import json

# load_dotenv()

# client = OpenAI()


# def get_weather(city: str):

#     url = f"https://wttr.in/{city}?format=j1"

#     response = requests.get(url)

#     data = response.json()

#     current = data["current_condition"][0]

#     return {
#         "city": city,
#         "temperature": current["temp_C"],
#         "humidity": current["humidity"],
#         "description": current["weatherDesc"][0]["value"]
#     }


# def main():

#     user_query = input("> ")

#     # simple city extraction
#     city = user_query.replace("weather in", "").strip()

#     weather = get_weather(city)

#     prompt = f"""
#     User asked weather for {city}

#     Weather Data:
#     {json.dumps(weather, indent=2)}

#     Explain this weather in a friendly way.
#     """

#     response = client.chat.completions.create(
#         model="gpt-4o",
#         messages=[
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ]
#     )

#     print(response.choices[0].message.content)


# if __name__ == "__main__":
#     main()