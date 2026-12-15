"""Application factory for the modernized account API."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from flask import Flask

from .routes import create_accounts_blueprint
from .services import AccountService, AccountStore


def create_app(config_overrides: Mapping[str, Any] | None = None) -> Flask:
    """Create a configured Flask application with isolated account state."""
    app = Flask(__name__)
    app.config.from_mapping(DEBUG=False, TESTING=False)
    app.config.from_prefixed_env("ACCOUNT_API")

    if config_overrides is not None:
        app.config.update(config_overrides)

    store = app.config.get("ACCOUNT_STORE")
    if store is None:
        store = AccountStore()
    elif not isinstance(store, AccountStore):
        raise TypeError("ACCOUNT_STORE must be an AccountStore instance")

    service = AccountService(store)
    app.extensions["account_store"] = store
    app.extensions["account_service"] = service
    app.register_blueprint(create_accounts_blueprint(service))

    return app
