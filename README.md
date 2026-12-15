# Finance Manager

## Project Overview

Finance Manager is a Python command-line application for tracking personal income and expenses in Peruvian soles (PEN). It is a software engineering portfolio project built around exact monetary arithmetic, a small layered architecture, and automated tests. The terminal interface is in Spanish.

## Current Features

- Record income and expenses with free-text categories. Categories retain their capitalization and internal spaces.
- View the transaction history in registration order, check the balance, or see a summary of income, expenses, and balance.
- Enter positive amounts using ASCII digits and an optional decimal point. Values must be exact to the cent. For example, `12.3400` is accepted, while `12.345` is rejected.
- Cancel a registration by entering `cancelar` at the amount prompt. Invalid input returns to the menu, and incomplete transactions are discarded.
- Start with an empty transaction list each time the application runs.

## Technology Stack

| Technology | Role |
|---|---|
| Python 3.13 | Application and standard-library tooling, including `Decimal`, `dataclasses`, and `unittest` |
| uv and uv_build | Project environment, lockfile, packaging, and console entry point |
| Ruff | Linting and formatting checks |
| Git and GitHub | Version control and repository hosting |
| Codex | AI-assisted development and review |

The application has no third-party runtime dependencies. [Project configuration](pyproject.toml) · [Lockfile](uv.lock)

## Software Architecture

The application uses the lightweight layered design recorded in [ADR-0001](docs/adr/0001-initial-architecture.md). Solid arrows show the runtime dependency direction. The dashed arrow shows a type-only reference.

```mermaid
flowchart LR
    Command["finance-manager console script"] --> Entry["__init__.py · main()"]
    Entry --> CLI["cli.py · menu and session"]
    CLI --> Services["services.py · registration, history, and totals"]
    Services --> Model["models.py · Transaction"]
    CLI -. type hints only .-> Model
```

- **CLI** owns the session's transaction list, parses input, and presents results. It accepts read and write functions so tests can drive the menu without a terminal.
- **Services** register validated transactions, return an ordered history snapshot, and calculate totals using integer cents before returning `Decimal` values.
- **Domain model** defines an immutable `Transaction` and enforces transaction type, amount, and category rules.

## Project Structure

```text
.
├── .agents/skills/architecture-review/SKILL.md
├── .codex/agents/
├── AGENTS.md
├── docs/
│   ├── adr/0001-initial-architecture.md
│   ├── design.md
│   └── requirements.md
├── src/finance_manager/
│   ├── __init__.py
│   ├── cli.py
│   ├── models.py
│   └── services.py
├── tests/
│   ├── test_cli.py
│   ├── test_models.py
│   └── test_services.py
├── .python-version
├── pyproject.toml
└── uv.lock
```

## Prerequisites

- Python 3.13, the project version pinned in [`.python-version`](.python-version), available locally or managed by uv.
- `uv` on your `PATH` to set up and run the project.
- `ruff` on your `PATH` to run the code quality checks.
- `git` to work with the checkout and check the diff.

## Installation and Setup

From the root of your local checkout, sync the project environment using the committed lockfile.

```sh
uv sync --locked
```

## Running the Application

```sh
uv run finance-manager
```

Choose an option from `1` to `6`. Enter amounts such as `42` or `42.50` without a currency symbol, grouping separator, or exponent. The application returns exit code `0` when you choose `6` or reach end of input (EOF), and `130` when interrupted with Ctrl+C.

## Usage Example

This abbreviated session records an income of `1200.00` and an expense of `45.50`, then displays the history and summary. The menu reappears between actions.

```text
Elige una opción: 1
Importe en S/. (o escribe cancelar): 1200.00
Categoría: Sueldo
Movimiento registrado.

Elige una opción: 2
Importe en S/. (o escribe cancelar): 45.50
Categoría: Transporte
Movimiento registrado.

Elige una opción: 3
Historial de movimientos
Ingreso | S/. 1200.00 | Sueldo
Gasto | S/. 45.50 | Transporte

Elige una opción: 5
Resumen financiero
Ingresos: S/. 1200.00
Gastos: S/. 45.50
Saldo: S/. 1154.50

Elige una opción: 6
Sesión finalizada.
```

## Automated Testing

```sh
uv run python -m unittest discover -s tests -v
```

The suite covers domain validation, exact arithmetic with large amounts and restrictive decimal contexts, registration order, and CLI flows driven by simulated input. CLI cases include invalid input, cancellation, independent sessions, and exit codes for EOF and keyboard interrupts. [Test suite](tests/)

## Code Quality

```sh
ruff check .
ruff format --check .
git diff --check
```

## AI-Assisted Software Engineering

Codex supports planning, implementation, and review. [`AGENTS.md`](AGENTS.md) defines the project conventions, task scope, authorization requirements, and multi-agent collaboration protocol. The repository's [`architecture-review` Agent Skill](.agents/skills/architecture-review/SKILL.md) provides a repeatable process for checking component boundaries and dependencies against requirements and architecture decisions.

| Custom agent | Responsibility |
|---|---|
| [`software-architect`](.codex/agents/software-architect.toml) | Reviews architectural decisions, responsibilities, and dependency direction. |
| [`backend-engineer`](.codex/agents/backend-engineer.toml) | Implements approved changes within assigned files and verifies contracts and tests. |
| [`qa-engineer`](.codex/agents/qa-engineer.toml) | Independently checks acceptance criteria, edge cases, and regressions. |

The CLI work followed a multi-agent workflow. The coordinator ran architecture and QA analysis in parallel and handed their findings, contracts, and acceptance criteria to Backend. After implementation, Architecture and QA independently reviewed the same version in read-only mode. The coordinator sent a reproduced exit-code defect back to Backend, and both reviewers verified the fix. A human approved the behavior and scope before implementation, and unresolved requirements or architecture decisions are escalated for human approval.

## Current Limitations

- Transactions exist only in memory and are lost when the process ends.
- The interface is Spanish-only and supports PEN as its single currency.
- Balance and summary calculations scan the session's transaction list on each request.
- The current application has no database, API, web UI, authentication, or integrated AI.

## Future Development

The following are possible extensions, subject to approved requirements.

| Area | Potential extension |
|---|---|
| Persistence | PostgreSQL for transaction storage across sessions. |
| API | FastAPI as another entry point to the application services. |
| Web interface | A React client that consumes the API. |
| Authentication | User accounts and separation of each user's financial records. |
| Deployment | Docker for packaging and a cloud environment for hosting and operation. |
| In-app AI | Category suggestions that the user reviews before saving a transaction. |

See the [functional requirements](docs/requirements.md), [design notes](docs/design.md), and [ADR evolution criteria](docs/adr/0001-initial-architecture.md#criterios-de-evolución).
