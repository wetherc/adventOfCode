#!/usr/bin/env bash

set -euo pipefail

for day in $(find . -type d | grep day | xargs -n1 | sort | xargs); do
    echo "Day $(echo ${day} | tr -dc '0-9')"
    { time python3 "${day}/solution.py" > /dev/null 2>&1; } 2>&1
    echo ""
done
