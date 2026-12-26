# Self-hosted runner for merge-queue builds

The `test` job in `.github/workflows/main.yaml` can run merge-queue builds on our
own EC2 machine, while pull requests and everything else stay on GitHub-hosted
runners. The same setup serves `ai4curation/ai-gene-review`.

A repository variable controls it:

```bash
# on: merge_group builds wait for a runner with this label
gh variable set MERGE_QUEUE_RUNNER --body merge-queue --repo monarch-initiative/dismech
# off: merge_group builds go back to ubuntu-latest
gh variable delete MERGE_QUEUE_RUNNER --repo monarch-initiative/dismech
```

There is no automatic fallback. While the variable is set and no runner is
online, queue builds wait until the queue's status-check timeout (240 minutes
here, 360 in ai-gene-review) and their PRs are then removed from the queue. Turn
the variable off first, then debug. Builds that are already waiting keep the old
label, so cancel those runs and queue their PRs again.

## How many runners

One runner runs one job at a time. Measured on successful merge-queue builds from
December 2026 (10, 17 and 26 December):

| | dismech | ai-gene-review |
|---|---|---|
| Median build time, once started | 51-58 min | 34-48 min |
| Median wait for a hosted runner | 0-3 min | 6-18 min |
| Builds started per hour | 3-7 | 5.5-6 |
| Builds running at once, average | 3-7 | 3-5 |

Both queues are set to build up to 8 entries at once. Turning the variable on
with fewer runners than the average row makes that queue slower than it is on
hosted runners, and entries at the back can reach the timeout. Allow 4 vCPU and
16 GB per runner, the size of a hosted one: the workflow runs four parallel
workers, and dismech's tests alone peak at about 8 GB.

## Machine

- **Type:** `m7i.xlarge` (4 vCPU, 16 GB, x86) per runner, or a larger `m7i` with
  one runner per 4 vCPU.
- **Image:** Ubuntu 26.04 x86. This is what `ubuntu-latest` means now. The
  dependency cache is keyed on the Ubuntu version, so a 24.04 machine cannot use
  the copy saved by builds of `main`.
- **Disk:** 100 GB gp3 for up to two runners, plus 40 GB for each further one.
- **Network:** no inbound rules. Connect with SSM Session Manager, or allow SSH
  from one address. Outbound HTTPS is enough for the runner.
- **Metadata:** require IMDSv2 with hop limit 1. Attach no IAM role except the SSM
  one, because jobs can read the role's credentials.
- **Cost (us-east-1):** about $147 a month on demand or $108 with a one-year
  savings plan per `m7i.xlarge`, plus $8 for each 100 GB of disk. Data sent out
  costs $0.09 per GB, and each dismech build uploads about 1 GB of ontology cache
  (see [Known differences](#known-differences-from-a-hosted-runner)).

## Setup

### 1. Launch with this user data

It installs packages and two scripts. It contains no secrets.

```bash
#!/bin/bash
set -euxo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update
# nodejs: ai-gene-review runs `node --test` without a setup-node step.
# zstd: without it actions/cache cannot read caches saved by hosted runners.
apt-get install -y build-essential ca-certificates curl git jq nodejs \
  python3 python3-venv tar unattended-upgrades unzip xz-utils zstd
mkdir -p /home/runner /opt/merge-queue-runner

cat > /opt/merge-queue-runner/job-started.sh <<'HOOK'
#!/usr/bin/env bash
# Runs before every job. A non-zero exit stops the job before any step runs.
set -euo pipefail
if [[ "$GITHUB_EVENT_NAME" != merge_group || "$GITHUB_REPOSITORY" != "$MERGE_QUEUE_REPO" ]]; then
  echo "::error::This runner only accepts merge_group builds of $MERGE_QUEUE_REPO (got $GITHUB_EVENT_NAME from $GITHUB_REPOSITORY)."
  exit 1
fi
# Start clean, as on a hosted runner. /tmp is private to this service.
if [[ -d "$GITHUB_WORKSPACE" ]]; then find "$GITHUB_WORKSPACE" -mindepth 1 -delete; fi
rm -rf "$HOME/.data"
find /tmp -mindepth 1 -maxdepth 1 ! -name 'dotnet-*' ! -name 'clr-*' -exec rm -rf {} +
HOOK

cat > /opt/merge-queue-runner/add-runner.sh <<'ADD'
#!/usr/bin/env bash
# Usage: add-runner.sh NAME OWNER/REPO REGISTRATION_TOKEN
set -euo pipefail
name=$1 repo=$2 token=$3
home=/home/$name dir=/home/$name/actions-runner
useradd --create-home --shell /bin/bash "$name"
install -d -o "$name" -g "$name" "$dir" "$home/work"
version=$(curl -fsSL https://api.github.com/repos/actions/runner/releases/latest | jq -r '.tag_name | ltrimstr("v")')
curl -fsSL "https://github.com/actions/runner/releases/download/v$version/actions-runner-linux-x64-$version.tar.gz" \
  | sudo -u "$name" tar xz -C "$dir"
"$dir/bin/installdependencies.sh"
cd "$dir"
sudo -u "$name" ./config.sh --unattended --url "https://github.com/${repo%%/*}" \
  --token "$token" --name "$(hostname)-$name" --labels merge-queue \
  --runnergroup Default --work /home/runner/work
./svc.sh install "$name"
unit=$(cat .service)
mkdir -p "/etc/systemd/system/$unit.d"
# Each service sees its own home at /home/runner, the path hosted runners use.
# dismech's ontology cache is only found again under that exact path.
cat > "/etc/systemd/system/$unit.d/merge-queue.conf" <<UNIT
[Service]
PrivateTmp=true
BindPaths=$home:/home/runner
Environment=LANG=C.UTF-8
Environment=MERGE_QUEUE_REPO=$repo
Environment=ACTIONS_RUNNER_HOOK_JOB_STARTED=/opt/merge-queue-runner/job-started.sh
Restart=always
RestartSec=10
UNIT
systemctl daemon-reload
./svc.sh start
ADD
chmod 755 /opt/merge-queue-runner/*.sh
```

### 2. Let the public repository use the runner group

On the Free plan an organization has only the `Default` runner group, and it
refuses public repositories until told otherwise. In each organization, go to
Settings → Actions → Runner groups → Default:

- Repository access: **Selected repositories**, only `dismech` (or
  `ai-gene-review`).
- Tick **Allow public repositories**.

### 3. Register the runners

In each organization, go to Settings → Actions → Runners → New runner → New
self-hosted runner, and copy only the token from the `config.sh` line. It expires
after an hour. On the machine:

```bash
sudo /opt/merge-queue-runner/add-runner.sh dismech-1 monarch-initiative/dismech <TOKEN>
sudo /opt/merge-queue-runner/add-runner.sh aigr-1 ai4curation/ai-gene-review <TOKEN>
```

Repeat with `dismech-2` and so on for more runners. Each should appear as *Idle*
on the Runners page with the label `merge-queue`.

### 4. Test, then switch on

1. On a branch of dismech, push a temporary workflow with
   `runs-on: merge-queue` that triggers on `push`. It must fail in *Set up runner*
   with "This runner only accepts merge_group builds". Do not switch on until it
   does. Repeat for ai-gene-review.
2. Set `MERGE_QUEUE_RUNNER` and watch the first few queue builds.

## Security

GitHub advises against self-hosted runners on public repositories. The `runs-on`
line is not a protection: a pull request from a fork runs the fork's copy of the
workflow, which can name the `merge-queue` label itself. What protects the
machine is `job-started.sh`, which refuses any event except `merge_group` before
a step runs. GitHub does not let a workflow change `GITHUB_EVENT_NAME`, and only
an approved PR that has been queued produces a `merge_group` event.

- Under Settings → Actions → General, also require approval for **all external
  contributors**. Both repositories currently ask only for first-time ones.
- Queued code does run on a machine that is kept between jobs. Keep no
  credentials on it, and do not use it for anything else.

## Upkeep

- **Runner software** updates itself when a job is assigned. A runner that falls
  63 days behind stops getting jobs.
- **Ubuntu** security updates install automatically. Reboot monthly for kernel
  updates, with `MERGE_QUEUE_RUNNER` off; the services start again on boot.
- **Work directories** are emptied by `job-started.sh` before each job, so each
  runner keeps at most one old checkout.
- **Logs:** `journalctl -u 'actions.runner.*'`, and `_diag/` in each
  `actions-runner` directory.
- **Remove a runner:** in its `actions-runner` directory, run `sudo ./svc.sh stop`,
  `sudo ./svc.sh uninstall`, then `sudo -u <name> ./config.sh remove --token <TOKEN>`
  with a removal token from the Runners page.

## Known differences from a hosted runner

- **Ontology cache.** Every dismech build saves its own copy of the cache, about
  1 GB, under its temporary queue branch, where no other build can read it. From
  EC2 that is about $0.09 of outbound data per build. Making
  `.github/actions/oak-cache` restore-only for `merge_group` would stop it.
- **Preinstalled tools.** Hosted images carry far more than the packages above.
  Python, `uv`, `just` and dismech's Node 20 are installed by the workflow. A
  missing tool shows up as "command not found", or as a skipped test.
