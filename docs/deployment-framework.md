# Documentation deployment framework

**Proposal:** Keep Sphinx and MyST as the baseline until maintainers decide whether the benefits of a migration justify the URL and content changes. Both options produce static HTML; neither requires a production application server.

| Option | Benefits | Checks before adoption |
| --- | --- | --- |
| Keep Sphinx/MyST | Preserves the existing MyST toctrees, local Make entry point and Read the Docs configuration. No MDX migration. | Keep the strict build green and check the rendered sidebar, embedded images, and links at the intended base path. |
| Docusaurus | Offers documentation versioning and an MDX component ecosystem. The [existing migration branch](https://github.com/blocktransfer/TAD3-docs/tree/5d55269a4f80bb8dbee76ab0dadd561310e0e43b) provides a concrete comparison. | Compare navigation parity and permalink redirects, run its local locked build, and verify overlapping version paths before changing any production workflow. |

## Verify the current static build

From the repository root:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r docs/requirements.txt
sphinx-build -W --keep-going -b html docs/source docs/_build/html
python -m http.server 8000 --directory docs/_build/html
```

Check the root page, Public Oversight, API index, and the Regulation D navigation. The generated site lives in `docs/_build/html`; do not commit the generated files. Keep hosting and framework choices separate: deploy only after approving the host, URL redirects, and a rollback to the last known working release.
