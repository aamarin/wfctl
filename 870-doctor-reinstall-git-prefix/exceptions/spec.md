# `spec` does not apply

No behavior change: docs/reference.md already documents both doctor remedies as 'uv tool install … git+https://github.com/aamarin/wfctl.git', and the code printed the bare URL uv can't parse. No significant design decision: the parse records the VCS name it already reads, and one helper builds the uv requirement from it; nothing published changes shape. No ownership change: direct_url.json stays parsed once in install/_provenance.py, and doctor still builds its remedy lines in cli.py.
