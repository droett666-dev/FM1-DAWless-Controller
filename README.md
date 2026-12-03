# FM1 DAWless Controller

Version 0.1.0 — experimental local Raspberry Pi controller.

## Quick start

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -e '.[dev]'
python -m fm1_controller.main
```

Open http://127.0.0.1:8000. Run `pytest` and `ruff check .` for tests and linting. On Raspberry Pi use `bash scripts/install.sh` and `bash scripts/start.sh`. See docs/ for architecture, hardware, security limitations and roadmap.

Two simulated FM1 devices represent Sloop and GR!mm. No physical MIDI messages are sent. Firmware capabilities, USB MIDI and BLE support remain unverified. No license selected yet.
