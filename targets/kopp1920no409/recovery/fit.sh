#!/bin/sh
set -eu
recovery_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
export GIT_NO_LAZY_FETCH=1
exec "${PYTHON:-python3}" -IB "$recovery_dir/refit.py" "$@"
