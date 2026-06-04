"""Repository layer — the only place that knows table and column names.

Each module exposes plain functions that take a :class:`~courier_service.database.Database`
and return typed domain models, keeping SQL out of the service and UI layers.
"""
