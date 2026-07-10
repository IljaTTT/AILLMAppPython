import requests
import urllib3

# Отключаем предупреждения (если используем verify=False)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Данные для авторизации
client_id = "019dd833-c6d0-75b9-96ad-bb0865952925"  # Замените на ваш
client_secret = "ca53ff97-35bd-4212-8dbb-c4289c371328"  # Замените на ваш
authorization_key = "MDE5ZGQ4MzMtYzZkMC03NWI5LTk2YWQtYmIwODY1OTUyOTI1OjkzN2QxOTlkLWQxZTctNGQ5MS1hYjkwLTExN2Q3ZjZlMDI0MA=="
import requests

url = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"

payload={
  'scope': 'GIGACHAT_API_PERS'
}
headers = {
  'Content-Type': 'application/x-www-form-urlencoded',
  'Accept': 'application/json',
  'RqUID': '6351c2e9-3169-4ed5-96de-4b82ef49acb9',
  'Authorization': f'Basic {authorization_key}'
}

response = requests.request("POST", url, headers=headers, data=payload, verify=False )

print(response.text)
