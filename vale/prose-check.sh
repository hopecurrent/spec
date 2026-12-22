#!/bin/sh
# SPDX-License-Identifier: LicenseRef-Proprietary
# prose-check.sh: the org's prose checks (vale.ini beside this file) over the
# Markdown lines a commit changes (docs/10-prose-checks-in-the-hook.md).
# A repo's .githooks/pre-commit runs it from the repo's top:
#   sh ../spec/vale/prose-check.sh
# Every alert on a changed line is shown. A warning or an error stops the
# commit; a suggestion does not (the owner, Nov 12: "the hook shoud stop
# commits"). Without Vale, or without the spec beside the repo, it says the
# prose was not checked and lets the commit through.
#
#   prose-check.sh              the staged change (the hook)
#   prose-check.sh FROM TO      the change between two revisions, read at TO
HERE="$(cd "$(dirname "$0")" && pwd -P)"
INI="$HERE/vale.ini"
TMPL="$HERE/line.tmpl"

# Vale is a native program on Windows, where a path from `pwd -P` is a Unix
# path (`/d/...`) it cannot open: `E100 [--config] Runtime error`. Hand it
# native paths there, and the path as it is everywhere else.
native() {
  if command -v cygpath >/dev/null 2>&1; then
    cygpath -w "$1"
  else
    printf '%s' "$1"
  fi
}
INI_NATIVE="$(native "$INI")"
TMPL_NATIVE="$(native "$TMPL")"

# Vale where installers put it, then PATH; Git Bash's PATH may lack it.
find_vale() {
  if [ -n "${VALE:-}" ] && [ -x "$VALE" ]; then
    echo "$VALE"
    return 0
  fi
  base="${LOCALAPPDATA:-$HOME/AppData/Local}"
  for v in \
    "$base"/Microsoft/WinGet/Packages/errata-ai.Vale_*/vale.exe \
    "$base"/Microsoft/WinGet/Links/vale.exe \
    "$HOME"/scoop/shims/vale.exe /c/ProgramData/chocolatey/bin/vale.exe \
    /usr/local/bin/vale /opt/homebrew/bin/vale /usr/bin/vale \
    "$HOME"/.local/bin/vale; do
    if [ -x "$v" ]; then
      echo "$v"
      return 0
    fi
  done
  command -v vale 2>/dev/null
}

V="$(find_vale)"
if [ -z "$V" ]; then
  echo "prose: Vale is not installed; prose not checked" >&2
  exit 0
fi

if [ $# -eq 0 ]; then
  FROM="--cached"
  TO=""
else
  FROM="$1"
  TO="$2"
fi
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
stop=0
# shellcheck disable=SC2086 # FROM and TO are one or two git arguments
for f in $(git diff $FROM $TO --name-only --diff-filter=ACMR -- '*.md'); do
  # the changed lines of this file, as "start count" pairs
  # One line per hunk, "start count" each; the newlines become spaces, since
  # awk's -v assignment dies on a newline in its value ("newline in string").
  ranges=$(git diff $FROM $TO -U0 -- "$f" \
    | sed -n 's/^@@ -[0-9,]* +\([0-9]*\),\{0,1\}\([0-9]*\) @@.*/\1 \2/p' \
    | tr '\n' ' ')
  git show "$TO:$f" >"$TMP/staged.md"
  (cd "$TMP" && "$V" --config "$INI_NATIVE" --output="$TMPL_NATIVE" staged.md \
    >alerts.txt 2>vale-err.txt)
  if [ $? -ge 2 ]; then
    echo "prose: Vale failed on $f; prose not checked:" \
      "$(head -n 1 "$TMP/vale-err.txt")" >&2
    continue
  fi
  out=$(awk -F: -v f="$f" -v r="$ranges" '
    BEGIN {
      n = split(r, a, /[ \n]/)
      for (i = 1; i < n; i += 2) { s[i] = a[i]; c[i] = (a[i + 1] == "" ? 1 : a[i + 1]) }
    }
    $1 ~ /^[0-9]+$/ {
      for (i in s) if ($1 + 0 >= s[i] + 0 && $1 + 0 < s[i] + c[i]) {
        m = $4
        for (k = 5; k <= NF; k++) m = m ":" $k
        print f ":" $1 ": " $2 " (" $3 "): " m
        break
      }
    }' "$TMP/alerts.txt")
  if [ -n "$out" ]; then
    echo "$out"
    if echo "$out" | grep -Eq ': (warning|error) \('; then stop=1; fi
  fi
done
if [ "$stop" = 1 ]; then
  echo "prose: a warning or an error is on a changed line; the commit stopped." \
    "Rewrite those lines and commit again." >&2
  exit 1
fi
exit 0
