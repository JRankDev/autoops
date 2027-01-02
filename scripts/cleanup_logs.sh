#!/usr/bin/env bash
# Archive and remove .log files older than 7 days.

DIR="${1:-$HOME/projects/autoops}"	# use $1 if given, otherwise the default
ARCHIVE="$DIR/logs-archive-$(date +%F).tar.gz"	# %F = date as 2026-12-29

# Count the old log files
COUNT=$(find "$DIR" -maxdepth 1 -name "*.log" -mtime +7 | wc -l)

if [ "$COUNT" -eq 0 ]; then
  echo "Nothing to clean in $DIR"
  exit 0				# stop the script, with success
fi

# Bundle them into one compressd archive
find "$DIR" -maxdepth 1 -name "*.log" -mtime +7 | tar -czvf "$ARCHIVE" -T -

# Delete the originals
find "$DIR" -maxdepth 1 -name "*.log" -mtime +7 -delete

echo "Archived $COUNT file(s) to $ARCHIVE"
