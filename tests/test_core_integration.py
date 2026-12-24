# Copyright 2026-present Orbit Contributors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Verify Orbit Auth models compose through Core's public ASGI contracts."""

from typing import Any

from orbit import Application, ApplicationConfig
from orbit.asgi import ASGIApplication, Request, Response
from orbit.security.context import current_principal

from orbit_auth import Identity, Principal, RoleAuthorizer


class StaticAuthenticator:
    """Return one deterministic Orbit Auth principal for a request."""

    def __init__(self, principal: Principal) -> None:
        self._principal = principal

    async def authenticate(self, request: Request) -> Principal:
        del request
        return self._principal


async def test_auth_models_compose_with_core_asgi_route_authorization() -> None:
    """Auth principals pass Core context checks and reach Auth route policy evaluation."""
    identity = Identity(subject="operator", provider="test")
    principal = Principal(identity=identity, roles=frozenset({"read"}))
    application = Application(ApplicationConfig(name="auth-integration"))

    @application.router.route("/private", name="private", roles=frozenset({"read"}))
    async def private(request: Request) -> Response:
        del request
        current = current_principal()
        assert current is not None
        return Response.text(current.identity.subject)

    asgi = ASGIApplication(
        application,
        authenticator=StaticAuthenticator(principal),
        authorizer=RoleAuthorizer(),
    )
    messages: list[dict[str, Any]] = []

    async def receive() -> dict[str, Any]:
        return {"type": "http.request", "body": b"", "more_body": False}

    async def send(message: dict[str, Any]) -> None:
        messages.append(message)

    async with application.running():
        await asgi(
            {"type": "http", "method": "GET", "path": "/private", "headers": []},
            receive,
            send,
        )

    assert messages[0]["status"] == 200
    assert messages[1]["body"] == b"operator"


async def test_auth_models_fail_closed_when_route_role_is_missing() -> None:
    """A valid principal without the route role receives Core's standard forbidden response."""
    principal = Principal(
        identity=Identity(subject="reader", provider="test"), roles=frozenset({"read"})
    )
    application = Application(ApplicationConfig(name="auth-denial-integration"))

    @application.router.route("/private", name="private", roles=frozenset({"write"}))
    async def private(request: Request) -> Response:
        del request
        return Response.text("unreachable")

    asgi = ASGIApplication(
        application,
        authenticator=StaticAuthenticator(principal),
        authorizer=RoleAuthorizer(),
    )
    messages: list[dict[str, Any]] = []

    async def receive() -> dict[str, Any]:
        return {"type": "http.request", "body": b"", "more_body": False}

    async def send(message: dict[str, Any]) -> None:
        messages.append(message)

    async with application.running():
        await asgi(
            {"type": "http", "method": "GET", "path": "/private", "headers": []},
            receive,
            send,
        )

    assert messages[0]["status"] == 403
    assert b"security.forbidden" in messages[1]["body"]
