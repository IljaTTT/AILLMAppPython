from langchain_community.callbacks.fiddler_callback import RESPONSE

from creds import *
import requests
url = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
cert_path = '/etc/ssl/certs/ca-certificates.crt'


payload={
  'scope': 'GIGACHAT_API_PERS'
}
headers = {
  'Content-Type': 'application/x-www-form-urlencoded',
  'Accept': 'application/json',
  'RqUID': '7f7714af-f3f0-4722-a249-35ef46f07200',
  'Authorization': f'Basic {authorization_key}'
}
response = requests.request("POST", url, headers=headers, data=payload, verify=cert_path)
response_json = response.json()
access_token = response_json['access_token']

with open("creds.py", "r+") as f:
    lines = f.readlines()
    f.seek(0)
    for line in lines:
        if line.startswith("access_token ="):
            f.write(f'access_token = "{access_token}"\n')
        else:
            f.write(line)
    f.truncate()