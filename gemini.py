from google import genai
import config
client = genai.Client(api_key= config.APIKEY)
def user_request(query):
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents = query,
    )

    return response.text
'''
def user_request2(query):
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
       contents= [{'role': 'user', 'parts': [{'text': query}]}],
    )

    return response.text'''