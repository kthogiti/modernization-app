"""Account state and business logic."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any


DEFAULT_ACCOUNTS: tuple[dict[str, Any], ...] = (
    {"id": 101, "name": "John", "balance": 50000},
    {"id": 102, "name": "David", "balance": 25000},
)


class AccountNotFoundError(Exception):
    """Raised when an account cannot be found."""


class AccountStore:
    """In-memory account storage with isolated, resettable state."""

    def __init__(self, initial_accounts: Iterable[Mapping[str, Any]] | None = None) -> None:
        source_accounts = DEFAULT_ACCOUNTS if initial_accounts is None else initial_accounts
        self._initial_accounts = tuple(dict(account) for account in source_accounts)
        self.reset()

    def reset(self) -> None:
        """Restore the store to its initial account set."""
        self._accounts = [dict(account) for account in self._initial_accounts]

    def list(self) -> list[dict[str, Any]]:
        """Return copies of all accounts."""
        return [dict(account) for account in self._accounts]

    def get(self, account_id: int) -> dict[str, Any]:
        """Return a copy of an account or raise when it does not exist."""
        for account in self._accounts:
            if account["id"] == account_id:
                return dict(account)
        raise AccountNotFoundError

    def create(self, name: str, balance: int | float) -> dict[str, Any]:
        """Create and store an account."""
        next_id = max((account["id"] for account in self._accounts), default=100) + 1
        account = {"id": next_id, "name": name, "balance": balance}
        self._accounts.append(account)
        return dict(account)

    def deposit(self, account_id: int, amount: int | float) -> dict[str, Any]:
        """Add an amount to an account and return the updated account."""
        for account in self._accounts:
            if account["id"] == account_id:
                account["balance"] += amount
                return dict(account)
        raise AccountNotFoundError


class AccountService:
    """Business operations for account resources."""

    def __init__(self, store: AccountStore) -> None:
        self._store = store

    def get_accounts(self) -> list[dict[str, Any]]:
        """Return all accounts."""
        return self._store.list()

    def get_account(self, account_id: int) -> dict[str, Any]:
        """Return one account."""
        return self._store.get(account_id)

    def create_account(self, name: str, balance: int | float) -> dict[str, Any]:
        """Create an account."""
        return self._store.create(name, balance)

    def deposit(self, account_id: int, amount: int | float) -> dict[str, Any]:
        """Deposit an amount into an account."""
        return self._store.deposit(account_id, amount)
