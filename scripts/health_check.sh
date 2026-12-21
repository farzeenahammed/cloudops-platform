
#!/usr/bin/env bash

BASE_URL="${1:-http://127.0.0.1:5000}"
LOG_DIR="logs"
LOG_FILE="$LOG_DIR/health_check.log"

mkdir -p "$LOG_DIR"

ENDPOINTS=(
    "/"
    "/health"
    "/system"
    "/system/uptime"
    "/network"
)

echo "================================="
echo " CloudOps Platform Health Check"
echo "================================="

FAILED=0

for ENDPOINT in "${ENDPOINTS[@]}"; do

    HTTP_CODE=$(curl -sS -o /dev/null \
        -w "%{http_code}" \
        --max-time 5 \
        "${BASE_URL}${ENDPOINT}") || HTTP_CODE="000"

    TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

    if [[ "$HTTP_CODE" =~ ^2[0-9][0-9]$ ]]; then
        RESULT="PASS"
    else
        RESULT="FAIL"
        FAILED=1
    fi

    MESSAGE="[$TIMESTAMP] [$RESULT] $ENDPOINT - HTTP $HTTP_CODE"

    echo "$MESSAGE"
    echo "$MESSAGE" >> "$LOG_FILE"

done

echo "================================="

if [[ "$FAILED" -eq 0 ]]; then
    echo "All application checks passed!"
else
    echo "Some application checks failed."
fi

echo "Log saved to: $LOG_FILE"

exit "$FAILED"
