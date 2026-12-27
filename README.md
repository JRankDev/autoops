# AutoOps

A lightweight FastAPI health-monitoring service that reports app status, host information and system metrics, built as a hands-on DevOps project.

## Endpoints

| Endpoint | Returns |
|---|---|
| `/health` | App status and a UTC timestamp |
| `/info` | Hostname, OS, Python version and app version |
| `/metrics` | CPU, memory and disk usage (%) |

Interactive API docs are available at `/docs` once the app is running.

## Running locally

```bash
git clone git@github.com:JRankDev/autoops.git
cd autoops
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Then open `http://localhost:8000/health`.

## Configuration

Settings are read from a `.env` file (not committed):

```
APP_VERSION=2.0.0
```

## Scripts

- `scripts/healthcheck.sh` checks `/health` every 10 seconds and restarts the app if it stops responding
- `scripts/check_metrics.py` warns when CPU usage goes over 50%
- `scripts/metrics_to_csv.py` records metrics to a CSV file
