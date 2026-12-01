import requests


BASE_URL = 'https://restful-booker.herokuapp.com'

response = requests.get(
    f'{BASE_URL}/ping',
    timeout=10,
)

print(response.status_code)
print(response.text)