# Architecture

Local browser -> FastAPI -> device abstraction -> simulated FM1. Hardware adapters, WebSocket and clock scheduling are future work. The simulator holds transient in-memory state. Example YAML files are not yet loaded. Default server binding is loopback; LAN access requires explicit FM1_HOST=0.0.0.0 on a trusted isolated network. No authentication yet; never expose to the internet.
