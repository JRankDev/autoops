import csv					# reads and writes csv files
import time
from datetime import datetime
import requests

URL = "http://localhost:8000/metrics"
cpu_readings = []				# an empty list to collect CPU values

with open("metrics.csv", "w", newline="") as f:		# open the file; it closes automatically
	writer = csv.writer(f)
	writer.writerow(["timestamp", "cpu", "memory", "disk"])		# header row

	for i in range (6):			# repeat 6 times: i = 0,1,2,3,4,5
		data = requests.get(URL, timeout=5).json()
		cpu = data["cpu_percent"]
		cpu_readings.append(cpu)	# add to the list
		writer.writerow([datetime.now().isoformat(), cpu, data["memory_percent"], data["disk_percent"]])
		print(f"Reading {i + 1}: cpu {cpu}%")
		time.sleep(5)

average = sum(cpu_readings) / len(cpu_readings)
print(f"Average CPU: {average:.1f}%")		# :.1f = one decimal place
