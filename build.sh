#!/usr/bin/env bash
# Costruisce la ISO di Salento Linux.
# Uso:  sudo ./build.sh pasticciotto     (KDE Plasma, edizione standard)
#       sudo ./build.sh tarallo          (Xfce, edizione leggera)
# Requisiti: host Debian/Ubuntu con `live-build` installato, ~15 GB liberi e internet.
set -euo pipefail

ED="${1:-}"
case "$ED" in pasticciotto|tarallo) ;; *) echo "Uso: sudo $0 pasticciotto|tarallo"; exit 1 ;; esac
[ "$(id -u)" -eq 0 ] || { echo "Serve root: sudo $0 $ED"; exit 1; }
command -v lb >/dev/null || { echo "Installa live-build: sudo apt install live-build"; exit 1; }

HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="$HERE/build-$ED"
rm -rf "$WORK"; mkdir -p "$WORK"; cd "$WORK"

# Tarallo: niente pacchetti "raccomandati" => immagine più piccola e leggera
if [ "$ED" = tarallo ]; then RECS=false; else RECS=true; fi

lb config \
  --distribution trixie \
  --architectures amd64 \
  --archive-areas "main contrib non-free-firmware" \
  --debian-installer none \
  --binary-image iso-hybrid \
  --apt-recommends "$RECS" \
  --bootappend-live "boot=live components quiet splash locales=it_IT.UTF-8 keyboard-layouts=it timezone=Europe/Rome hostname=salento-$ED" \
  --iso-application "Salento Linux ($ED)" \
  --iso-publisher "Salento Linux community" \
  --iso-volume "SALENTO_${ED^^}" \
  --image-name "salento-linux-$ED"

# Configurazione comune + specifica dell'edizione
mkdir -p config
cp -a "$HERE/base/config/." config/
cp -a "$HERE/editions/$ED/config/." config/

# Marcatore edizione e sfondi
mkdir -p config/includes.chroot/etc config/includes.chroot/usr/share/backgrounds/salento
echo "$ED" > config/includes.chroot/etc/salento-edition
cp "$HERE"/artwork/*.png "$HERE"/artwork/*.svg config/includes.chroot/usr/share/backgrounds/salento/

chmod +x config/hooks/live/*.hook.chroot config/includes.chroot/usr/local/bin/*

lb build 2>&1 | tee "$WORK/build.log"
echo
echo "Fatto! ISO in: $WORK/"
ls -lh "$WORK"/*.iso 2>/dev/null || true
