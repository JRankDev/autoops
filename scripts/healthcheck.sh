#!/usr/bin/env bash
# Restart the AutoOps app whenever /health doesn't answer 200.

APP_DIR="$HOME/projects/autoops"	# where the project lives
URL="http://localhost:8000/health"	# what we check
INTERVAL=10				# seconds between checks
LOG="$APP_DIR/healthcheck.log"		# where we record what happened

start_app() {				# a function: a named block we can reuse
  cd "$APP_DIR"
  nohup .venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 >> "$APP_DIR/app.log" 2>&1 &
}

while true; do				# loop forever
  STATUS=$(curl -s -o /dev/null -w "%{http_code}" --max-time 5 "$URL")
  if [ "$STATUS" != "200" ]; then		
    echo "[$(date)] App down (status: $STATUS). Restarting..." >> "$LOG"
    pkill -f "uvicorn app.main:app"	# clear any stuck copy
    sleep 2
    start_app
  else
    echo "[$(date)] App healthy" >> "$LOG"
  fi
  sleep "$INTERVAL"
done
