import os
from gigachat import GigaChat
from creds import cert_path, authorization_key
os.environ['SSL_CERT_FILE'] = cert_path

# Создаем объект, передавая путь к сертификатам
giga = GigaChat(
    credentials=authorization_key,
    model='GigaChat-2',
    verify_ssl_certs=False

)

response = giga.chat("Как посмотреть сколько токенов осталось?")
print(response.choices[0].message.content)
