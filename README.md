# awesome-python

Curated Python packages, selection notes and a practical evaluation exercise.

**Developer preview · MIT**

## Selection guide

| Dependency | Use case | Installation starting point |
|---|---|---|
| [pydantic](https://pypi.org/project/pydantic) | Validate typed data | `python -m pip install pydantic` |
| [httpx](https://pypi.org/project/httpx) | Test synchronous or asynchronous clients | `python -m pip install httpx` |
| [sqlalchemy](https://pypi.org/project/sqlalchemy) | Model transactions | `python -m pip install sqlalchemy` |
| [alembic](https://pypi.org/project/alembic) | Version database migrations | `python -m pip install alembic` |
| [pytest](https://pypi.org/project/pytest) | Parameterize edge cases | `python -m pip install pytest` |
| [ruff](https://pypi.org/project/ruff) | Check code style | `python -m pip install ruff` |

## Evaluation exercise

Apply a migration to an empty database and a populated fixture. Roll back each and compare restored rows.

The [machine-readable list](packages.json) is a shortlist. Check the upstream release, license, platform support and setup steps before adopting. Replace version markers with a compatible release. The offline check validates structure only.

## Check locally

```sh
python3 check.py
```

See [next steps](ROADMAP.md) and [contribution guidance](CONTRIBUTING.md).
