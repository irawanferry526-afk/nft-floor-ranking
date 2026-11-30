#!/usr/bin/env bash
# Pembungkus unit systemd. Parameter dibaca dari pull.args supaya kohort bisa diganti tanpa
# menyentuh unit. Format: SLUGS="a,b,c" dan DAYS="45"
set -euo pipefail
cd /home/ubuntu/nft-research
# shellcheck disable=SC1091
source ./pull.args
exec /usr/bin/python3 probe_floor.py "$SLUGS" "$DAYS"
