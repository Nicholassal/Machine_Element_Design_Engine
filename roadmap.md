# Roadmap

## Phase 1: Foundation

- Establish repository architecture.
- Define backend package boundaries.
- Create frontend, dataset, theory, validation, docs, and scripts foundations.
- Add placeholders for intentionally empty directories.

## Phase 2: Domain Contracts

- Define input and output schemas for shaft analysis.
- Add material and stock data access interfaces.
- Define theory registry records and citation metadata.
- Create textbook validation fixture formats.

## Phase 3: Engineering Modules

- Implement shaft analysis in `backend/app/core/shafts`.
- Implement fatigue workflows in `backend/app/core/fatigue`.
- Implement stress concentration lookup and interpolation modules.
- Add unit handling, geometry utilities, and stock catalog integration.

## Phase 4: Validation and Optimization

- Add textbook validation cases with traceable references.
- Add regression test suites for engineering modules.
- Introduce optimization workflows after domain calculations are validated.

## Phase 5: Frontend Workflows

- Build UI workflows against backend contracts.
- Add result visualizations without embedding equations in UI code.
- Add example projects and guided workflows.
