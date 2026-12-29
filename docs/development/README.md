# orbit-auth development

Use a development environment with the required Orbit Core dependency available, then run:

```bash
python -m pip install -e '.[dev]'
pip-audit --skip-editable --progress-spinner off
pytest
ruff check src tests
ruff format --check src tests
mypy
python -m build
```

Keep vendor SDKs and provider transports in the relevant `orbit-auth-*` integration. Add tests for
credential redaction, invalid and boundary input, cancellation, and deny-by-default behavior.
Credential-bearing live tests must be opt-in and use dedicated non-production identities.

No current test, build, type-check, or dependency-audit result is recorded in this guide. Run the
commands above against the revision under review. Editable Core is skipped by pip-audit and is
audited in its own repository. Hosted CI also installs each built archive into a separate temporary
target without resolving dependencies and verifies imports from both targets. These checks do not
establish provider interoperability.

## Release readiness

CI builds a wheel and source distribution for validation. Build success does not verify artifact
installation or release provenance.

Before a first release:

- Review Python support, Core dependency bounds, license metadata, and the packaged README.
- Require the hosted CPython 3.11–3.14 matrix, including dependency audit and artifact builds, on the
  exact release commit.
- Install and exercise the built wheel and source distribution in clean environments against the
  released Orbit Core dependency. Inspect artifact contents and metadata, including `Requires-Python`
  and dependency bounds.
- Complete the security and compatibility review for the provider-neutral authentication and
  authorization contracts and their supported adapters.
- Review release permissions and artifact provenance through the project's release process.
