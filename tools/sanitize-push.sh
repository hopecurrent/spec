#!/bin/sh
# SPDX-License-Identifier: LicenseRef-Proprietary
# The publication check that every repo's pre-push hook runs from the spec: a
# push to the public GitHub org stops when tools/sanitize.py, beside this
# file, finds a personal name, a machine path, or a secret in the tree or the
# history of what is pushed. A push to any other remote goes on.
#
# The history read is the commits the push adds, since a push stops only what
# it is about to publish: for a ref the remote has, those after the remote's
# commit; for a new ref, or a remote commit this clone does not hold, those
# not on any ref of the remote, which is the whole history when the remote
# has none. A ref the push deletes is not read. The tree read is that of the
# commit pushed, what a reader of the repo sees, not the working folder.
#
# A repo's .githooks/pre-push finds the spec and hands over git's arguments
# and standard input:
#   exec sh "<spec>/tools/sanitize-push.sh" "$@"
#
# Python 3 is `python3` where it runs, else `python`. On Windows `python3` is
# a Store alias that prints a hint and exits 49, so being on the PATH is not
# enough: each name must run.
remote="$1"
url="$2"
case "$url" in
  *github.com[:/]hopecurrent/*) ;;
  *) exit 0 ;;
esac
tool="$(dirname -- "$0")/sanitize.py"
# On Windows (MSYS) a hook hands the script a POSIX path, `/d/...`, which the
# native Python the check runs cannot open; give the tool the Windows form,
# which both the shell and Python take.
if command -v cygpath >/dev/null 2>&1; then
  tool="$(cygpath -m "$tool")"
fi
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
zero=0000000000000000000000000000000000000000
status=0
while read -r local_ref local_sha _ remote_sha; do
  [ "$local_sha" = "$zero" ] && continue
  if [ "$remote_sha" != "$zero" ]     && git cat-file -e "$remote_sha^{commit}" 2>/dev/null; then
    set -- --history "$remote_sha..$local_sha"
  else
    set -- --history "$local_sha" --not-on="$remote"
  fi
  if ! "$py" "$tool" --root . --tree "$local_sha" "$@"; then
    echo "pre-push: $local_ref has material that must not be published" >&2
    status=1
  fi
done
exit "$status"
