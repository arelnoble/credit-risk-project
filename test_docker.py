import requests


host = 'credit-risk-serving-env.eba-vufywh5k.us-east-1.elasticbeanstalk.com'
url = f'http://{host}/predict'

customer = {
    "job": "retired",
    "duration": 445,
    "poutcome": "success"
}

response = requests.post(url, json=customer).json()
print(response)