import requests

API_KEY = "YOUR_OPENROUTER_API_KEY"

def get_health_prediction(glucose, haemoglobin, cholesterol):

    prompt = f"""
    Patient Details:

    Glucose: {glucose}
    Haemoglobin: {haemoglobin}
    Cholesterol: {cholesterol}

    Give short health risk prediction in one sentence.
    """

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "deepseek/deepseek-chat-v3-0324:free",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    try:

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=payload
        )

        result = response.json()

        prediction = result["choices"][0]["message"]["content"]

        return prediction

    except:
        return "Unable to generate prediction"