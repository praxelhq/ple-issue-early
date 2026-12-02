#!/usr/bin/env bash
set -euo pipefail
umask 077
: "${TASK:?}" "${ARM:?}" "${PLE_TRANSPORT:?}" "${PLE_ORIGIN:?}" "${PLE_PIN:?}" "${PLE_TICKET:?}" "${PLE_MODEL_KEY:?}"
[[ "${GITHUB_ACTIONS:-}" == true && "${RUNNER_ENVIRONMENT:-}" == github-hosted && "$TASK" =~ ^[a-z0-9-]+$ ]]
[[ "$ARM" == opus || "$ARM" == sonnet || "$ARM" == control ]]
work="$RUNNER_TEMP/ple-evaluation"
mkdir -p "$work/tasks" "$work/packet/diagnostics"
cd "$work"
# This job has a fresh GitHub-hosted VM. Free only preinstalled SDKs unused by PLE.
sudo rm -rf /usr/local/lib/android /usr/share/dotnet /usr/local/.ghcup /opt/ghc /opt/hostedtoolcache/CodeQL
# Give the large office-app stack disk-backed headroom on this disposable runner.
if [[ "$TASK" == pre-application-capacity-response ]]; then
    # These language SDKs and browser bundles are unused by the official Docker build.
    sudo rm -rf /usr/local/share/powershell /usr/local/share/chromium /usr/local/share/boost /opt/az
    free_mib=$(df --output=avail -BM / | tail -1 | tr -cd '0-9')
    if (( free_mib > 36000 )); then
        sudo fallocate -l 5G /ple-runner.swap
        sudo chmod 600 /ple-runner.swap
        sudo mkswap /ple-runner.swap >/dev/null
        sudo swapon /ple-runner.swap || true
    fi
fi
curl -fsSL --retry 3 https://github.com/jpillora/chisel/releases/download/v1.12.0/chisel_1.12.0_linux_amd64.gz -o transport.gz
echo "f3f180f1d93aa72cce4e6386f98cc06569a0146fbd65eb4423cf83e6434bcfe6  transport.gz" | sha256sum -c - >/dev/null
gzip -dc transport.gz > transport && chmod 700 transport
AUTH="$PLE_TRANSPORT" ./transport client --fingerprint "$PLE_PIN" "$PLE_ORIGIN" 127.0.0.1:41371:127.0.0.1:41371 172.17.0.1:41371:127.0.0.1:41371 127.0.0.1:41374:127.0.0.1:41374 >transport.log 2>&1 &
transport_pid=$!
trap 'kill "$transport_pid" 2>/dev/null || true' EXIT
for n in $(seq 1 45); do
    if curl -fsS --retry 0 --max-time 90 -H "Authorization: Bearer $PLE_TICKET" "http://127.0.0.1:41374/task/$TASK" -o task.tgz 2>/dev/null; then break; fi
    sleep 2
done
if ! test -s task.tgz; then echo "Private task transfer failed"; exit 2; fi
tar -xzf task.tgz -C tasks
echo "Pinned task received."
# A tiny request keeps the task tunnel active while Docker builds the office stack.
# No project inputs or outputs are written to the public job log.
(
    while sleep 55; do
        curl -sS --max-time 8 -o /dev/null -I http://127.0.0.1:41374/ || true
        echo "Private run active. Disk and memory available (MiB): $(df --output=avail -BM / | tail -1 | tr -cd '0-9') $(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo)"
    done
) &
heartbeat_pid=$!
trap 'kill "$heartbeat_pid" "$transport_pid" 2>/dev/null || true' EXIT

# No secrets or competition data in source repositories, Actions logs, caches, or public artifacts.
git clone -q https://github.com/google-research/ple.git kit
git -C kit checkout -q 5cf736f8b6e6f28eea71cae52de0c3bedaa88fa2
git clone -q https://github.com/praxelhq/ple-issue-early.git entry
git -C entry checkout -q "$HARNESS_SHA"
python3 -m venv "$work/uv-env"
"$work/uv-env/bin/pip" -q install uv
export PATH="$work/uv-env/bin:$HOME/.local/bin:$PATH"
cd kit
uv sync --quiet
uv tool install --quiet harbor==0.20.0 --with websockets
printf "MODEL_PROXY_URL=http://127.0.0.1:41371\nMODEL_PROXY_KEY=%s\n" "$PLE_MODEL_KEY" > "$work/kit.env"
extra=()
if [[ "$ARM" == sonnet ]]; then
    sed -i -e "s/^name: .*/name: issue-and-check-sonnet/" -e "s|google-cloud/claude-opus-5-5|openai-compatible/claude-sonnet-5-5\nmodel_base_url: https://api.anthropic.com/v1|" "$work/entry/submission.yaml"
    git -C "$work/entry" -c user.name="PLE dev evaluator" -c user.email=noreply@users.noreply.github.com commit -qam "Local Sonnet comparison"
    printf "MODEL_API_KEY=%s\n" "$PLE_MODEL_KEY" >> "$work/kit.env"
    extra=(--model-base-url http://127.0.0.1:41371/v1)
fi
echo "Starting the official evaluator."
set +e
uv run python eval/run.py "$work/entry" --env-file "$work/kit.env" --tasks-dir "$work/tasks" --tasks "$TASK" --out "$work/out" --attempts 1 --trials 1 "${extra[@]}" > "$work/evaluation.log" 2>&1
evaluation_status=$?
set -e
if [[ -d "$work/entry/artifacts" ]]; then cp -a "$work/entry/artifacts" "$work/packet/"; fi
if [[ -f "$work/out/results.json" ]]; then cp "$work/out/results.json" "$work/packet/"; fi
tail -c 160000 "$work/evaluation.log" > "$work/packet/diagnostics/evaluator.log"
if [[ -d "$work/out" ]]; then
    find "$work/out" -type f \( -name exception.txt -o -name trial.log -o -name job.log -o -name harbor.log -o -name trajectory.json -o -name paper_score.json -o -name metrics.json \) -print0 |
      while IFS= read -r -d "" item; do
        relative="${item#"$work/out/"}"
        mkdir -p "$work/packet/diagnostics/$(dirname "$relative")"
        if [[ "$item" == */trajectory.json ]]; then cp "$item" "$work/packet/diagnostics/$relative"
        else tail -c 160000 "$item" > "$work/packet/diagnostics/$relative"; fi
      done
fi
printf "%s\n" "$evaluation_status" > "$work/packet/exit-code"
tar -C "$work/packet" -czf "$work/result.tgz" .
curl -fsS --retry 3 --retry-delay 3 --max-time 180 -X PUT -H "Authorization: Bearer $PLE_TICKET" --upload-file "$work/result.tgz" "http://127.0.0.1:41374/result/$GITHUB_RUN_ID/$ARM/$TASK" >/dev/null
echo "Private result delivered. Evaluator exit code $evaluation_status."
exit "$evaluation_status"
