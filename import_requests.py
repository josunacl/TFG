import requests

url = "https://www.habitaclia.com/viviendas-alberic.htm"
response = requests.get(url)
print(response.text)

