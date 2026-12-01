#!/bin/bash
# usage: fetch.sh URL name  -> saves to dl/name.html
D=/tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/dl
curl -s -L -m 40 "$1" -o "$D/$2.html" -w "%{http_code} %{size_download}\n"
