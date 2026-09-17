# Warehouse tools

Pick lists, receiving and cycle counts for the Halbreck warehouses.

- `api/`: the warehouse API (Python, FastAPI) on the warehouse database.
- `frontend/`: the screens the floor uses on the handheld scanners.

Releases are tagged `vX.Y.Z`; the release pipeline builds both images from the tag and releases them to each
environment in turn.
