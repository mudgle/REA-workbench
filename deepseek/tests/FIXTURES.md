# Hosted firmware fixtures for CI

The public repository intentionally excludes ECU binaries. The CI workflow runs
syntax checks, rebuilds the suite and packages releases without them. To make
the Node and browser regression suites run on GitHub-hosted runners, upload the
private fixture archive to an HTTPS location you control and configure two
repository secrets:

- `EDC15_FIXTURES_URL` — direct download URL of the fixture ZIP
- `EDC15_FIXTURES_SHA256` — optional but recommended SHA-256 of that ZIP

`tools/make_fixture_bundle.py` creates the archive from only the local
fixtures referenced by the suites (ECU images plus the three EDC definition packs and the generated multimap reference image):

```bat
python tools\make_fixture_bundle.py
```

Do not commit the archive or put it on the public site. A ZIP made from the
current local fixtures is 5,203,320 bytes with SHA-256
`D23F549DC1FDEEE63B95C0BC46608D9EAD9E537C87BA11663ECAE94ED453EA6B`.

The workflow uses the private `mudgle/edc15-fixtures-private` repository through a
read-only deploy key stored as `EDC15_FIXTURES_DEPLOY_KEY`. It checks out the
archive, verifies `EDC15_FIXTURES_SHA256`, unzips it into `deepseek/`, then runs
the Node suite and all 12 headless browser suites. A URL-based private download
remains supported via `EDC15_FIXTURES_URL`. If neither secret exists, the
workflow still builds/packages and shows a notice that the firmware suites were
skipped.

This archive contains proprietary ECU firmware. Use an unlisted/private URL,
rotate it if it leaks, and keep the GitHub secrets restricted to trusted
workflows. Pull requests from forks do not receive repository secrets, so they
will run only the fixture-free checks unless you use a trusted branch/runner.
