# Contributing to docker-crypto-miner

## Check the files without running a workload

Use Git, Bash, Python 3 and yamllint from the clone root. No wallet, mining pool, cloud account or Docker daemon is required.

```sh
bash -n src/xmrig/entrypoint.sh
python3 -m json.tool package.json >/dev/null
yamllint -d '{rules: {key-duplicates: enable}}' docker-compose.yaml
git diff --check
```

Expect no diagnostics. These commands check syntax, duplicate YAML keys and whitespace. They do not build or run the image.

Follow the [hook setup guide](.lefthook/README.md) to install Task, Lefthook, Gitleaks and Python 3. Install actionlint for the workflow check and yamllint for Compose. The check parses the scripts under `src/` and the EC2 user data script with their respective shells. It rejects malformed JSON and non-finite constants in `src/xmrig/config/xmrig.json` without running the container. Run `task hooks` once per clone, `task staged` before committing and `task check` before pushing.

Both build stages use the official Alpine image from Docker Hub so Dependabot can resolve base image updates. For changes to the base image, verify the manifest includes amd64, arm64 and arm/v7 before publishing. Do not publish arm/v6: XMRig supports ARM from ARMv7.

The runtime stage upgrades the Alpine packages, so a new publication includes the security fixes released after the base image. An image that is already published does not change.

## Releases

Run `Manual - Semantic Release` on `main`. It is the only way to publish: nobody types a version.

1. semantic-release reads the commits since the last tag, picks the version and creates the Git tag and the GitHub release.
2. The same run builds that tag and pushes the image with the same version, plus `latest`, `main` and `edge`.
3. The changelog update goes to a review branch. Merge its pull request before the next release.

When no commit needs a new version, the run ends without a tag and without an image. A new run does not rebuild a version that already has an image.

| When a run fails | What to do |
| --- | --- |
| No tag was created | Start a new run |
| The tag exists, but the GitHub release or the image is missing | Use "Re-run failed jobs" on that run, before the next release: a later re-run moves `latest` back |
| The changelog entry is missing | Copy it to `CHANGELOG.md` from the GitHub release: a re-run does not write it |

## Review by change type

| Change | Evidence to include |
| --- | --- |
| [Entrypoint](src/xmrig/entrypoint.sh) | The affected variable, its default and how a missing value is handled |
| [Image](Dockerfile) | The build stage, source and expected runtime files |
| [Compose](docker-compose.yaml) | How the service supplies the changed input |
| [Infrastructure](infra/README.md) | The target environment and resources the change would affect |

## Pull requests

Branch from `main` and use a Conventional Commit title. Describe one change, the expected behavior, the commands run and anything untested. Use placeholders for private data. Keep wallet addresses, configuration files with secrets and live logs out of examples.

Only run workloads on systems where the owner and provider permit them. Report security issues privately to the maintainer.
