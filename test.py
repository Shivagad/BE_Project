
import requests
import json

# Single API call
response = requests.post(
  url="https://openrouter.ai/api/v1/chat/completions",
  headers={
    "Authorization": "Bearer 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",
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



