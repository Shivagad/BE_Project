

import requests
import json

# Single API call
response = requests.post(
  url="https://openrouter.ai/api/v1/chat/completions",
  headers={
    "Authorization": "Bearer apikey",
    "Content-Type": "application/json",
  },
  data=json.dumps({
    "model": "openai/gpt-3.5-turbo",
    "messages": [
        {
          "role": "user",
          "content": "bubble sort code in c++"
        }
      ]
  })
)

response = response.json()
if 'choices' in response:
    print(response['choices'][0]['message']['content'])
else:
    print("Error in response:", response)



