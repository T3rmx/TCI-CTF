#!/bin/sh
set -e
cd "$(dirname "$0")/.."
docker compose up -d --build
echo
echo "TCI CTF is up: http://localhost:8080"
