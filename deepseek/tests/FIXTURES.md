# Hosted firmware fixtures for CI

The public repository intentionally excludes ECU binaries. The CI workflow runs
syntax checks, rebuilds the suite and packages releases without them. To make
the Node and browser regression suites run on GitHub-hosted runners, upload the
private fixture archive to an HTTPS location you control and configure two
repository secrets:

- `EDC15_FIXTURES_URL` — direct download URL of the fixture ZIP
- `EDC15_FIXTURES_SHA256` — optional but recommended SHA-256 of that ZIP

`tools/make_fixture_bundle.py` creates the archive from only the 12 local
fixtures referenced by the suites:

```bat
python tools\make_fixture_bundle.py
```

Do not commit the archive or put it on the public site. A ZIP made from the
current local fixtures is 2,283,868 bytes with SHA-256
`C63F2460BEA5F896D3F3EA1A5769B46D3B50F0FBB44D8615B4D1220B7BBBEA91`.

The workflow's **Restore hosted firmware fixtures** step verifies the optional
checksum, unzips the archive into the `deepseek` working directory and checks
for the DF fixture before the test steps run. If the URL secret is absent the
workflow still succeeds and shows a notice that the firmware suites were
skipped.

This archive contains proprietary ECU firmware. Use an unlisted/private URL,
rotate it if it leaks, and keep the GitHub secrets restricted to trusted
workflows. Pull requests from forks do not receive repository secrets, so they
will run only the fixture-free checks unless you use a trusted branch/runner.
