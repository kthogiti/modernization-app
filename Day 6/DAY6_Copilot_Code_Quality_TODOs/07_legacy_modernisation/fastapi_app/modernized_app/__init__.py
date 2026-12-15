"""FastAPI application factory for the account API."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from fastapi import FastAPI

from .routes import create_accounts_router
from .services import AccountService, AccountStore


def create_app(
    config_overrides: Mapping[str, Any] | None = None,
    *,
    store: AccountStore | None = None,
) -> FastAPI:
    """Create an isolated FastAPI account application."""
    overrides = dict(config_overrides or {})
    app = FastAPI(title="Account API", debug=bool(overrides.get("DEBUG", False)))
    app.state.config = overrides

    account_store = store or AccountStore()
    account_service = AccountService(account_store)
    app.state.account_store = account_store
    app.state.account_service = account_service
    app.include_router(create_accounts_router(account_service))

    return app
