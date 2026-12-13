#!/usr/bin/env bash
# Run on an empty, disposable, funded Linux GPU VM. No private inputs.
set -euo pipefail
umask 077
cd "$(dirname "$0")"
test "$(uname -s)" = Linux
test "${QAB_APPROVED_REMOTE:-}" = one-fit
test ! -e out
test ! -e allow-one-fit
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv
python3.12 verify.py
python3.12 generate.py | cmp - train.jsonl
mkdir -p model
get_weight() {
    local item="$1"
    [[ "$item" =~ ^model/[a-zA-Z0-9_.-]+$ ]] || return 1
    if ! sha256sum -c --quiet <(grep -F "  $item" weights.sha256) 2>/dev/null; then
        curl -qfsSL --proto '=https' --proto-redir '=https' --retry 4 --retry-all-errors \
            --connect-timeout 20 --max-time 900 \
            "https://huggingface.co/upstage/SOLAR-10.7B-v1.0/resolve/5a06298f374dae1fb918d73fba72c7722ce71d36/${item#model/}" \
            -o "$item.partial"
        mv "$item.partial" "$item"
    fi
}
export -f get_weight
awk '{print $2}' weights.sha256 | xargs -n 1 -P 5 bash -ec 'get_weight "$1"' _ &
weights=$!
python3.12 -m venv .venv
.venv/bin/python -m pip --disable-pip-version-check install --no-cache-dir --quiet --require-hashes --only-binary=:all: -r requirements.txt
.venv/bin/python -m pip check
wait "$weights"
sha256sum -c weights.sha256
.venv/bin/python -m pip freeze > runtime.txt
echo 'Environment ready.'
