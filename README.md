# Machine Element Design Engine

Machine Element Design Engine is a modular engineering platform for machine element design workflows. The first project phase is focused on clean architecture and traceable foundations, not production calculation logic.

## Project Scope

- Backend engineering logic belongs in isolated modules under `backend/app/core`.
- Frontend code consumes API contracts and must not contain engineering equations.
- Theory references, datasets, validation cases, and optimization workflows are separated so they can mature independently.
- Textbook validation is treated as a first-class project concern.

## Repository Layout

- `backend/` - Python API, domain modules, orchestration services, and backend tests.
- `frontend/` - UI foundation and client-side application structure.
- `datasets/` - Raw and processed data sources for materials, stock sizes, and standards.
- `theory/` - Theory registry notes, references, and textbook source metadata.
- `validation/` - Textbook cases, benchmarks, regression fixtures, and manual validation notes.
- `docs/` - Architecture, validation, and development documentation.
- `examples/` - Future user-facing example workflows.
- `notebooks/` - Exploratory analysis notebooks that should not become production logic.
- `scripts/` - Utility entry points for data import and validation workflows.

## Development Status

This repository currently contains scaffolded foundations only. Engineering equations, design standards, material libraries, stock catalogs, and optimization routines should be added in focused modules with tests and validation references.
