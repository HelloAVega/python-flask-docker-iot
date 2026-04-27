import random
import time

import requests


API_URL = "http://api:5000/humidity"


while True:
	humidity = round(random.uniform(30, 80), 2)
	payload = {"humidity": humidity}

	try:
		response = requests.post(API_URL, json=payload, timeout=5)
		print("Dato enviado:", payload, "Código:", response.status_code)
	except requests.RequestException as exc:
		print("Error al enviar dato:", exc)

	time.sleep(3)