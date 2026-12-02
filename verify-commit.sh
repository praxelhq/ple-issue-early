#!/usr/bin/env bash
set -euo pipefail
umask 077
work="$RUNNER_TEMP/ple-final-check"
mkdir -p "$work"
cd "$work"
curl -fsSL --retry 3 https://github.com/jpillora/chisel/releases/download/v1.12.0/chisel_1.12.0_linux_amd64.gz -o transport.gz
echo "f3f180f1d93aa72cce4e6386f98cc06569a0146fbd65eb4423cf83e6434bcfe6  transport.gz" | sha256sum -c - >/dev/null
gzip -dc transport.gz > transport && chmod 700 transport
AUTH="$PLE_TRANSPORT" ./transport client --fingerprint "$PLE_PIN" "$PLE_ORIGIN" 127.0.0.1:41371:127.0.0.1:41371 172.17.0.1:41371:127.0.0.1:41371 >transport.log 2>&1 &
p=$!
trap 'kill "$p" 2>/dev/null || true' EXIT
git clone -q https://github.com/google-research/ple.git kit
git -C kit checkout -q 5cf736f8b6e6f28eea71cae52de0c3bedaa88fa2
git clone -q https://github.com/praxelhq/ple-issue-early.git entry
git -C entry checkout -q "$HARNESS_SHA"
test "$(git -C entry rev-parse HEAD)" = "$HARNESS_SHA"
python3 -m venv "$work/venv"
"$work/venv/bin/pip" -q install uv
export PATH="$work/venv/bin:$PATH"
printf "MODEL_PROXY_URL=http://127.0.0.1:41371\nMODEL_PROXY_KEY=%s\n" "$PLE_MODEL_KEY" > "$work/verify.env"
cd kit
uv run python -m kit artifacts "$work/entry" --json > "$work/artifacts.json"
python -c 'import json,sys;x=json.load(open(sys.argv[1]));print("Official artifact check:",x["accepted"],x["counts"]);assert x["accepted"]' "$work/artifacts.json"
uv run python -m kit check "$work/entry" --env-file "$work/verify.env"
