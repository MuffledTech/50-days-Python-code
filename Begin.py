import requests  # to make HTTP requests

# 1. URL of a free API that gives random advice
url = "https://api.adviceslip.com/advice"

try:
    response = requests.get(url)   # send GET request
    data = response.json()         # parse JSON response

    # 2. Extract advice text
    advice = data['slip']['advice']
    print("💡 Random Advice for You:")
    print(advice)

except Exception as e:
    print("❌ Something went wrong:", e)
