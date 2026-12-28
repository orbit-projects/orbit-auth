# Changelog

All notable changes to `orbit-auth` are recorded here. This project is in alpha; APIs may change
before a stable release.

## Unreleased

- Remove outdated local test and build results from release guidance.
- Require S256 PKCE challenges to use the exact 43-character base64url form.
- Install the built wheel and source distribution into isolated targets and import the installed
  package in CI.
- Document workspace installation because Core and Auth are not available from PyPI.
- Make Orbit Auth identity and principal models compatible with Core's shared security context,
  and cover authenticated route authorization through the public ASGI boundary.
- Introduce provider-neutral authentication and authorization capabilities, including opt-in Basic
  and bearer authentication, token/JWKS/OAuth contracts, and role/policy authorization.
- State the supported CPython 3.11–3.14 range in the README.
