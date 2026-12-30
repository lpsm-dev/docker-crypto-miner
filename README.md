<!-- BEGIN_DOCS -->
<a name="readme-top"></a>

# Docker Crypto Miner

This repository packages [XMRig](https://github.com/xmrig/xmrig) in a container for study of how a miner is configured and started. It is for educational use. Review a cloud provider's terms before running a miner on rented equipment.

[![CI](https://github.com/lpsm-dev/docker-crypto-miner/actions/workflows/_task-check.yaml/badge.svg)](https://github.com/lpsm-dev/docker-crypto-miner/actions/workflows/_task-check.yaml)

<!-- START_TABLE_OF_CONTENTS -->

[1. Inspect the project](#1-inspect-the-project)<br>
&nbsp;&nbsp;&nbsp;[1.1. Git hooks](#11-git-hooks)<br>
[2. Configuration](#2-configuration)<br>
[3. Run the container](#3-run-the-container)<br>
[4. Concepts](#4-concepts)<br>
[5. Documents](#5-documents)<br>

<!-- END_TABLE_OF_CONTENTS -->

## 1. Inspect the project

Use Git, Bash and Python 3 to inspect the project without starting a miner. From the repository root, run the following checks.

```sh
bash -n src/xmrig/entrypoint.sh
python3 -m json.tool package.json >/dev/null
```

Both commands finish silently on success. The [entrypoint](src/xmrig/entrypoint.sh) is the runtime interface. Compare its inputs with the [Compose service](docker-compose.yaml) before changing defaults. See [Contributing](CONTRIBUTING.md) for local checks and review guidance.

The [Dockerfile](Dockerfile) builds the image. The [infrastructure examples](infra/README.md) cover separate deployment targets. Reviewing these files requires no running workload.

### 1.1. Git hooks

For the [local hooks](.lefthook/README.md), install Task, Lefthook, Gitleaks, yamllint, actionlint alongside Python 3. Run `task hooks` once per clone. Before each commit, `task staged` checks the index for whitespace errors and secrets. Before each push, `task check` runs the project checks.

## 2. Configuration

The preferred way to configure XMRig is a JSON configuration file, because it is more flexible than the CLI. The CLI does not cover every XMRig feature.

| Name | Description |
|---|---|
| MINING_POOL | URL of mining server |
| MINING_COIN | Coin to mining |
| REFERRAL_CODE | Param to educe mining rater |
| WALLET_ADDRESS | Wallet address |
| WORKER_NAME | Worker name |
| XMRIG_CONFIG_FILE | XMRig config file, fixed at `/usr/src/mining/config/xmrig.json` |

## 3. Run the container

This example starts the published image. Replace the wallet placeholder with your own address. Available tags are listed on the [package page](https://github.com/lpsm-dev/docker-crypto-miner/pkgs/container/docker-crypto-miner/versions).

```sh
docker container run \
  --restart unless-stopped --name crypto-miner -d \
  -e MINING_POOL="rx.unmineable.com:3333" \
  -e MINING_COIN="SHIB" \
  -e REFERRAL_CODE="7lkr-kmhq" \
  -e WALLET_ADDRESS="<your-wallet-address>" \
  -e WORKER_NAME="docker-mining" \
  ghcr.io/lpsm-dev/docker-crypto-miner:main
```

The image is built for `linux/amd64`, `linux/arm64` and `linux/arm/v7`. XMRig does not support ARMv6 boards, such as the Raspberry Pi Zero, Zero W and Pi 1.

Follow logs with `docker logs -f crypto-miner` or `docker logs --tail 1000 crypto-miner`. Kubernetes examples are in [infra/README.md](infra/README.md).

## 4. Concepts

These notes stay at a high level. Prefer the upstream documentation when a detail changes.

XMRig is an open-source miner that can use the RandomX algorithm on CPU. A typical pool user string looks like this:

```sh
xmrig.exe -o rx.unmineable.com:3333 -a rx -k -u COIN:YOUR_ADDRESS.WORKER_NAME#REFERRAL_CODE -p x pause
```

- **COIN**: the currency being mined, for example ADA, TRX or WIN. Keep the `:` between the currency and the address.
- **YOUR_ADDRESS**: a valid address for that currency. Some currencies need a specific network, such as TRC20 for USDT on TRON.
- **WORKER_NAME**: any name for the worker.
- **REFERRAL_CODE**: the pool parameter used to reduce the mining rate.

Unmineable is a mining pool that accepts CPU miners. RandomX is a proof-of-work algorithm optimized for general-purpose CPUs. ASIC hardware is built for mining and is a different class of machine from a general-purpose CPU.

Pay attention to container images. Cryptojacking campaigns have used rogue images and exposed Docker daemons.

## 5. Documents

- [XMRig configuration wizard](https://xmrig.com/wizard)
- [Unmineable](https://unmineable.com)
- [CHANGELOG.md](CHANGELOG.md)
- [Open an issue](https://github.com/lpsm-dev/docker-crypto-miner/issues)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- END_DOCS -->
