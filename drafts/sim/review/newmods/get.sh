#!/bin/bash
# usage: get.sh URL [grep-regex]
D=/tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/pages
f=$D/$(echo "$1" | md5sum | cut -c1-10).html
code=$(curl -s -L -m 25 -A "Mozilla/5.0 (research)" -o "$f" -w "%{http_code} %{url_effective}" "$1")
echo "HTTP $code"
python3 -I /tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/bin/txt.py "$f" "${2:-}"
