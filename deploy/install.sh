#!/usr/bin/env bash
# Install or refresh the live checkout: virtualenv, package, systemd units. Idempotent. Does not enable the
# timers. Run from the live checkout on main, never 08:30-10:00 or 21:45-22:30 ET (refused below).
#     bash deploy/install.sh
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
now=$((10#$(TZ=America/New_York date +%H%M)))
if { [ "$now" -ge 830 ] && [ "$now" -lt 1000 ]; } || { [ "$now" -ge 2145 ] && [ "$now" -lt 2230 ]; }; then
  echo "refused: men's protected window (08:30-10:00 and 21:45-22:30 ET)" >&2
  exit 1
fi

[ -d "$REPO/.venv" ] || python3.12 -m venv "$REPO/.venv"
nice -n 10 "$REPO/.venv/bin/pip" install -q -e "$REPO[dev]"

for f in "$REPO"/deploy/systemd/wcbb-*; do
  sed -e "s#@REPO@#$REPO#g" -e "s#@USER@#$(id -un)#g" "$f" | sudo tee "/etc/systemd/system/$(basename "$f")" >/dev/null
  echo "installed /etc/systemd/system/$(basename "$f")"
done
sudo systemctl daemon-reload
echo "done. Enable with: sudo systemctl enable --now wcbb-odds.timer wcbb-stale.timer"
