import os
import ssl
from gigachat import GigaChat
from creds import access_token, cert_path

import requests

os.environ['SSL_CERT_FILE'] = '/etc/ssl/certs/ca-certificates.crt'

url = "https://gigachat.devices.sberbank.ru/api/v1/models/"

payload={}
headers = {
  'Accept': 'application/json',
  'Authorization': f'Bearer {access_token}'
}

response = requests.request("GET", url, headers=headers, data=payload, verify=cert_path)

print(response.text)

