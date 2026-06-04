# Deployment Guide

The Courier Service System is a command-line application. "Deployment" therefore
means **building and distributing** the package and **provisioning a database**.

## 1. Build distributable artifacts

```bash
pip install build
python -m build
```

This produces, in `dist/`:

- `courier_service_system-2.0.0-py3-none-any.whl` (wheel)
- `courier_service_system-2.0.0.tar.gz` (source distribution)

Install the built wheel anywhere:

```bash
pip install courier_service_system-2.0.0-py3-none-any.whl
courier-service --version
```

## 2. Choose & provision a database

### Option A — SQLite (simplest)

No server required. The app creates and seeds the database file on first run.

```bash
export DB_BACKEND=sqlite
export SQLITE_PATH=/var/lib/courier/courier_service.db
courier-service --init-db   # optional: pre-create + seed
courier-service
```

Back up by copying the `.db` file.

### Option B — MySQL (production)

```bash
pip install "courier-service-system[mysql]"

export DB_BACKEND=mysql
export MYSQL_HOST=your-db-host
export MYSQL_PORT=3306
export MYSQL_USER=courier_app
export MYSQL_PASSWORD=***          # inject via your secrets manager
export MYSQL_DATABASE=courier_service_system

courier-service --init-db          # creates DB, schema, and seed data
courier-service
```

The app issues `CREATE DATABASE IF NOT EXISTS` and creates all tables. For
locked-down environments, create the schema manually instead:

```bash
mysql -h "$MYSQL_HOST" -u "$MYSQL_USER" -p < src/courier_service/data/schema.sql
mysql -h "$MYSQL_HOST" -u "$MYSQL_USER" -p < src/courier_service/data/seed.sql
```

## 3. Configuration & secrets

- Never commit real credentials. Use environment variables or a secrets manager.
- Copy `.env.example` → `.env` for local/dev use (it is git-ignored).
- Grant the application DB user only the privileges it needs
  (`SELECT, INSERT` plus `CREATE` if you let it build the schema).

## 4. Containerizing (example)

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir ".[mysql]"
ENTRYPOINT ["courier-service"]
```

```bash
docker build -t courier-service .
docker run -it --rm \
  -e DB_BACKEND=mysql -e MYSQL_HOST=... -e MYSQL_PASSWORD=... \
  courier-service
```

> The app is interactive, so run containers with `-it`.

## 5. Releasing on GitHub

1. Update `version` in `pyproject.toml` and add a `CHANGELOG.md` entry.
2. Tag the release: `git tag v2.0.0 && git push --tags`.
3. The CI workflow builds and uploads the `dist/` artifacts.
4. (Optional) Publish to PyPI with `twine upload dist/*`.

## CI/CD

The included [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) runs on
every push and PR:

1. **Lint & types** — `ruff`, `black --check`, `mypy`.
2. **Test matrix** — `pytest` on Python 3.9–3.12 across Linux and Windows.
3. **Build** — builds the wheel/sdist and verifies it installs and runs.
