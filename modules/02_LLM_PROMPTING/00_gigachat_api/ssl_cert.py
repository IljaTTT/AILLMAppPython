import ssl
import certifi

# Проверка, что сертификаты видны Python
print(f"Python использует сертификаты из: {certifi.where()}")

# Проверка соединения с сервером
import socket
import ssl

context = ssl.create_default_context()
try:
    with socket.create_connection(("gigachat.devices.sberbank.ru", 443), timeout=5) as sock:
        with context.wrap_socket(sock, server_hostname="gigachat.devices.sberbank.ru") as ssock:
            print(f"✓ SSL соединение установлено")
            print(f"Версия TLS: {ssock.version()}")
            cert = ssock.getpeercert()
            print(f"Выдан для: {cert['subject']}")
except Exception as e:
    print(f"Ошибка SSL: {e}")
