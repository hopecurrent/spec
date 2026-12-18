#!/bin/sh
# SPDX-License-Identifier: LicenseRef-Proprietary
# The publication check that every repo's pre-push hook runs from the spec: a
# push to the public GitHub org stops when tools/sanitize.py, beside this
# file, finds a personal name, a machine path, or a secret in the tree or the
# history of what is pushed. A push to any other remote goes on.
#
# A repo's .githooks/pre-push finds the spec and hands over git's arguments
# and standard input:
#   exec sh "<spec>/tools/sanitize-push.sh" "$@"
#
# Python 3 is `python3` where it runs, else `python`. On Windows `python3` is
# a Store alias that prints a hint and exits 49, so being on the PATH is not
# enough: each name must run.
url="$2"
case "$url" in
  *github.com[:/]hopecurrent/*) ;;
  *) exit 0 ;;
esac
tool="$(dirname -- "$0")/sanitize.py"
if [ ! -f "$tool" ]; then
  echo "pre-push: $tool is not here; the sanitizer did not run" >&2
  exit 1
fi
py=
for name in python3 python; do
  if command -v "$name" >/dev/null 2>&1 \
    && "$name" -c 'import sys; sys.exit(sys.version_info < (3, 8))' >/dev/null 2>&1; then
    py=$name
    break
  fi
done
if [ -z "$py" ]; then
  echo "pre-push: no Python 3 runs here (python3 or python); the sanitizer did not run" >&2
  exit 1
fi
status=0
while read -r local_ref local_sha _; do
  [ "$local_sha" = "0000000000000000000000000000000000000000" ] && continue
  if ! "$py" "$tool" --root . --tree --history "$local_sha"; then
    echo "pre-push: $local_ref has material that must not be published" >&2
    status=1
  fi
done
exit "$status"
