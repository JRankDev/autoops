from fastapi import FastAPI			# the web framework
from datetime import datetime, timezone		# for timestamps
import platform, os, psutil			# system info and metrics
from dotenv import load_dotenv

app = FastAPI(title="AutoOpsMonitor", version="1.0.0")
load_dotenv()					 # read .env into the environment
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")  # read a setting, with a default

@app.get("/health")			# when someone requests GET /health...
def health():				# ...run this function
	return {"status": "ok", "timestamp": datetime.now(timezone.utc).isoformat()}

@app.get("/info")
def info():
	return {
	   "hostname": platform.node(),
	   "os": platform.system(),
	   "python": platform.python_version(),
	   "version": APP_VERSION,
	}

@app.get("/metrics")
def metrics():
	return {
	   "cpu_percent": psutil.cpu_percent(interval=1),
	   "memory_percent": psutil.virtual_memory().percent,
	   "disk_percent": psutil.disk_usage("/").percent,
	}
