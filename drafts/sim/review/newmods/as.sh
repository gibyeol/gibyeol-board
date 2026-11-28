#!/bin/bash
# usage: as.sh country id out  -> fetch app store page (following one redirect) and print desc+reviews+whats new
c=$1; id=$2; out=$3
code=$(curl -s -o /dev/null -w '%{http_code}' -m 15 "https://apps.apple.com/$c/app/id$id")
u="https://apps.apple.com/$c/app/id$id"
if [ "$code" = "301" ]; then u=$(curl -s -o /dev/null -w '%{redirect_url}' -m 15 "$u"); fi
curl -s -m 25 --compressed -o "$out" "$u"
echo "== $c $id code=$code size=$(wc -c < $out)"
