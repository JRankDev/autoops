import time
import requests			# makes HTTP requests, like curl in Python

URL = "http://localhost:8000/metrics"
THRESHOLD = 50

while True:
  try:
    data = requests.get(URL, timeout=5).json()		# call the API, read the JSON
    cpu = data["cpu_percent"]
    if cpu > THRESHOLD:
      print(f"WARNING: CPU at {cpu}%")
    else:
      print(f"OK: CPU at {cpu}%")
  except requests.RequestException as e:		# app down, refused, timeout
      print(f"ERROR:could not reach the app ({e})")
  time.sleep(10)
