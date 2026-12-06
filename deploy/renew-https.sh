#!/bin/sh
# Renew certificates and make Nginx load the current certificate files.
set -eu
cd "$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"

cert=/var/lib/docker/volumes/openverse_letsencrypt/_data/live/openverse.site/fullchain.pem
before=$(sha256sum "$cert")
docker compose run --rm certbot renew --quiet
after=$(sha256sum "$cert")
docker compose exec -T frontend nginx -t
docker compose exec -T frontend nginx -s reload

if [ "$before" != "$after" ]; then
    systemctl try-restart x-ui
fi
