# AGENTS.md — Homeline

Part of **Ownline Labs** — local-first apps you actually own.

## Overview
Privacy-first Alexa replacement and live-wallpaper Home Assistant dashboard stack.

- **Dashboard:** `dashboard/build.py`, `dashboard/themes.py`, `dashboard/deploy.sh`, `dashboard/live-wallpaper.sh`, static assets in `dashboard/www/`
- **Voice stack:** `voice-stack/satellite/` (openWakeWord / Linux Voice Assistant helpers), `voice-stack/wyoming-failover/wyoming_failover.py`, `voice-stack/kokoro-tts/`
- **Shopping PWA:** `shopping-pwa/` (`index.html`, `manifest.json`, `server.py`, `sw.js`)
- **Telemetry:** `telemetry/metrics.py`, `telemetry/publish.py`
- **Messages bridge:** `messages-bridge/` (Go module `gmessages-bridge`, see `go.mod`)
- **Gallery:** `docs/index.html` (`https://ownlinelabs.github.io/homeline/`)

## Core Rules
- **Local-first & privacy-first.** Keep audio, telemetry, and household data local to the user's hardware. Never commit tokens, credentials, or personal device IDs.
- **Stdlib Python where possible.** Avoid adding third-party Python dependencies to `dashboard/`, `shopping-pwa/`, `telemetry/`, or `voice-stack/` helper scripts.
- **Graceful failover.** Changes to `wyoming_failover.py` or satellite watchdogs must preserve automatic fallback and avoid blocking voice pipelines.
- **Org links:** Point repo and GitHub Pages URLs to `ownlinelabs`.

## Verification
Run the smoke tests before committing:

```bash
python3 -m unittest discover -s tests -v
```

If you modify `messages-bridge/`, also verify the Go module builds cleanly (when Go is installed):

```bash
cd messages-bridge && go vet ./...
```
