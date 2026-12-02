#!/usr/bin/env bash
set -euo pipefail
wheel=/tmp/pip-25.3-py3-none-any.whl
curl --fail --silent --show-error --location \
  https://files.pythonhosted.org/packages/44/3c/d717024885424591d5376220b5e836c2d5293ce2011523c9de23ff7bf068/pip-25.3-py3-none-any.whl -o "$wheel"
echo "9655943313a94722b7774661c21049070f6bbb0a1516bf02f7c8d5d9201514cd  $wheel" | sha256sum --check
PYTHONPATH="$wheel" python3 -m pip --disable-pip-version-check install \
  --no-cache-dir --only-binary=:all: --target /opt/harness/deps -r requirements.txt
