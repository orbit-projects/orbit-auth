# orbit-auth development

```bash
python -m pip install -e ../orbit-core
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

The current local quality matrix passes on CPython 3.11, 3.12, 3.13, and 3.14: all 104 tests,
Ruff lint and format checks, strict mypy, dependency audits, and wheel/sdist builds pass on each
interpreter. Editable Core is skipped by pip-audit and is audited in its own repository. Hosted CI
also installs each built archive into a separate temporary target without resolving dependencies
and verifies imports from both targets. These are local and hosted package checks; provider
interoperability remains separate evidence.

## Release readiness

Orbit Auth is an unpublished `0.1.0` alpha package. The upstream repository has no version tag or
GitHub release. Its CI builds a wheel and source distribution for validation but has no package
publishing job; build success does not verify artifact installation or release provenance.

Before a first release:

- Update the package version and replace the `Unreleased` changelog heading with a dated release
  entry. Review Python support, Core dependency bounds, license metadata, and the packaged README.
- Require the hosted CPython 3.11–3.14 matrix, including dependency audit and artifact builds, on the
  exact release commit.
- Install and exercise the built wheel and source distribution in clean environments against the
  released Orbit Core dependency. Inspect artifact contents and metadata, including `Requires-Python`
  and dependency bounds.
- Complete the security and compatibility review for the provider-neutral authentication and
  authorization contracts and their supported adapters.
- Add and review a protected publishing workflow with build provenance and short-lived credentials,
  such as trusted publishing with OIDC where the registry supports it. Verify registry ownership and
  release permissions before enabling publication.

Until those gates and the publishing workflow are in place, do not publish from a local checkout or
describe this package as a published release.
