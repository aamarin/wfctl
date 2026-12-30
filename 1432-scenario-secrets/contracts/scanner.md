# Contract: the search for secrets

`_secrets.py` is the only module that starts gitleaks.

## The call

```text
gitleaks stdin --no-banner --log-level error --config <live_scenarios/gitleaks.toml>
  --ignore-gitleaks-allow --max-decode-depth 5
  --report-format json --report-path - --exit-code 0
```

1. The working folder is new and empty.
2. The environment holds only `PATH`.
3. The text goes in on standard input. The report comes back on standard output and is never written to a file.
4. The call has 120 seconds.

| Result | Means |
| --- | --- |
| Exit 0 and a JSON list | The search finished. The list can be empty |
| Any other exit code, no list, or no answer in time | The search couldn't finish |

An error from gitleaks is never printed, since it could quote the text.

## The test before each attempt

The runner builds a made-up GitHub token and searches three texts. The first two must each give the token, and the third must give nothing:

1. The token by itself.
2. The token beside `gitleaks:allow`.
3. A sentence with no token.

Any other answer, or a missing gitleaks, stops the run.

## What the cleaning pass opens

| On the disk | How it's searched |
| --- | --- |
| JSON lines and other text | As text, and as the text inside its JSON strings |
| `.gz` | Decompressed |
| `.tar.gz` | Each member, with its name and link target |
| A folder with `HEAD` and `objects/` | Every Git object, every ref, and Git's own text files |
| Any other file | As bytes |
| Another compressed format, by its first bytes | The attempt isn't stored |

A file with no secret in it is copied byte for byte. An archive is packed again only if something in it changed.
