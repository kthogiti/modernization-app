"""HTTP routes for the account API."""

from __future__ import annotations

from flask import Blueprint, Response, jsonify, request
from werkzeug.exceptions import BadRequest, UnsupportedMediaType

from .services import AccountNotFoundError, AccountService
from .validators import RequestValidationError, validate_create_account, validate_deposit


def _parse_json_request(error_message: str = "Invalid request") -> object:
    """Parse a JSON request and normalize parsing failures."""
    if not request.is_json:
        raise RequestValidationError(error_message)

    try:
        return request.get_json(cache=False)
    except (BadRequest, UnsupportedMediaType):
        raise RequestValidationError(error_message) from None


def create_accounts_blueprint(service: AccountService) -> Blueprint:
    """Create a blueprint bound to an account service."""
    blueprint = Blueprint("accounts", __name__)

    @blueprint.route("/accounts", methods=["GET"])
    def get_accounts() -> Response:
        """Return all accounts."""
        return jsonify(service.get_accounts())

    @blueprint.route("/accounts", methods=["POST"])
    def create_account() -> Response | tuple[Response, int]:
        """Create an account from a validated JSON request."""
        try:
            name, balance = validate_create_account(_parse_json_request())
            account = service.create_account(name, balance)
        except RequestValidationError as error:
            return jsonify({"error": str(error)}), 400

        return jsonify(account), 201

    @blueprint.route("/accounts/<int:account_id>", methods=["GET"])
    def get_account(account_id: int) -> Response | tuple[Response, int]:
        """Return one account."""
        try:
            account = service.get_account(account_id)
        except AccountNotFoundError:
            return jsonify({"error": "Account not found"}), 404

        return jsonify(account)

    @blueprint.route("/accounts/<int:account_id>/deposit", methods=["POST"])
    def deposit(account_id: int) -> Response | tuple[Response, int]:
        """Add a validated deposit amount to an account."""
        try:
            amount = validate_deposit(_parse_json_request("Invalid amount"))
            account = service.deposit(account_id, amount)
        except RequestValidationError as error:
            return jsonify({"error": str(error)}), 400
        except AccountNotFoundError:
            return jsonify({"error": "Account not found"}), 404

        return jsonify(account)

    return blueprint
