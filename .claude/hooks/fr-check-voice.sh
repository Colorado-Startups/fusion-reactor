#!/usr/bin/env bash
# Fusion Reactor voice gate, in one place.
#
# Call sites, as actually wired:
#   1. .claude/settings.json PostToolUse (Write|Edit) via fr-on-edit.sh.
#   2. .githooks/pre-commit, on staged files.
#   3. .github/workflows/voice-check.yml, on files changed in a pull request.
#
# Usage:
#   bash fr-check-voice.sh FILE [FILE ...]
#   bash fr-check-voice.sh --self-test
#
# Exit codes:
#   0  no FAIL finding: clean, warnings only, or the check could not run.
#   1  at least one FAIL finding, as graded by voice_lint.py.

set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
LINT="$REPO_ROOT/04_tools/voice_lint.py"
EXEMPT_FILE="$REPO_ROOT/04_tools/voice_exempt.txt"

is_prose() {
  case "$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]')" in
    *.md|*.mdx|*.txt) return 0 ;;
    *) return 1 ;;
  esac
}

read_exempt_patterns() {
  [ -r "$EXEMPT_FILE" ] || return 0
  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in
      ''|'#'*) continue ;;
    esac
    printf '%s\n' "$line"
  done < "$EXEMPT_FILE"
}

is_exempt() {
  local rel="$1" pattern
  while IFS= read -r pattern; do
    [ -z "$pattern" ] && continue
    # shellcheck disable=SC2254
    case "$rel" in
      $pattern) return 0 ;;
    esac
  done <<EOF
$(read_exempt_patterns)
EOF
  return 1
}

run_check() {
  if [ "$#" -eq 0 ]; then
    return 0
  fi

  if ! command -v python3 >/dev/null 2>&1; then
    echo "fr-check-voice: python3 not found; skipping the voice check." >&2
    return 0
  fi
  if [ ! -r "$LINT" ]; then
    echo "fr-check-voice: $LINT not found or unreadable; skipping." >&2
    return 0
  fi

  local targets=() f rel
  for f in "$@"; do
    rel="${f#"$REPO_ROOT"/}"
    rel="${rel#./}"
    if is_prose "$f" && ! is_exempt "$rel" && [ -r "$f" ]; then
      targets+=("$f")
    fi
  done

  if [ "${#targets[@]}" -eq 0 ]; then
    return 0
  fi

  local output status
  output="$(python3 "$LINT" -- "${targets[@]}" 2>&1)"
  status=$?

  if [ "$status" -eq 2 ]; then
    echo "fr-check-voice: voice_lint.py could not read a file; skipping." >&2
    echo "$output" >&2
    return 0
  fi

  if [ -n "$output" ]; then
    echo "$output"
  fi

  if [ "$status" -eq 0 ]; then
    return 0
  fi
  if [ "$status" -eq 1 ] && grep -qE ':[0-9]+: FAIL \[' <<<"$output"; then
    return 1
  fi
  echo "fr-check-voice: voice_lint.py exited $status without a FAIL finding;" \
       "could not verify, skipping." >&2
  return 0
}

self_test() {
  local ok=0 tmp
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' RETURN

  printf '# Bad\n\nA line with an em dash %s here.\n' "$(printf '\xe2\x80\x94')" > "$tmp/bad.md"
  printf '# Clean\n\nThis line is plain and direct.\n' > "$tmp/clean.md"
  printf '# Warn\n\nThis line is arguably fine.\n' > "$tmp/warn.md"
  printf '# Crash\n\nNot UTF-8: \xff\xfe\n' > "$tmp/crash.md"
  printf 'not prose\n' > "$tmp/thing.py"

  run_check "$tmp/bad.md" >/dev/null 2>&1
  if [ "$?" -eq 1 ]; then
    echo "self-test: known-bad sample flagged: OK"
  else
    ok=1; echo "self-test: known-bad sample NOT flagged: FAIL"
  fi

  run_check "$tmp/clean.md" >/dev/null 2>&1
  if [ "$?" -eq 0 ]; then
    echo "self-test: known-clean sample passes: OK"
  else
    ok=1; echo "self-test: known-clean sample raised a finding: FAIL"
  fi

  local warn_out
  warn_out="$(run_check "$tmp/warn.md" 2>/dev/null)"
  if [ "$?" -eq 0 ] && grep -qE ':[0-9]+: WARN \[' <<<"$warn_out"; then
    echo "self-test: warning-only sample prints and exits 0: OK"
  else
    ok=1; echo "self-test: warning-only sample did not print and exit 0: FAIL"
  fi

  run_check "$tmp/crash.md" >/dev/null 2>&1
  if [ "$?" -eq 0 ]; then
    echo "self-test: a lint crash fails open: OK"
  else
    ok=1; echo "self-test: a lint crash blocked like a FAIL: FAIL"
  fi

  local i
  { printf '# Many\n\n'; for i in $(seq 1 2500); do
      printf 'Line %s has an em dash %s here.\n\n' "$i" "$(printf '\xe2\x80\x94')"; done; } > "$tmp/many.md"
  run_check "$tmp/many.md" >/dev/null 2>&1
  if [ "$?" -eq 1 ]; then
    echo "self-test: a FAIL in large output still blocks: OK"
  else
    ok=1; echo "self-test: a FAIL in large output failed open: FAIL"
  fi

  run_check "$tmp/thing.py" >/dev/null 2>&1
  if [ "$?" -eq 0 ]; then
    echo "self-test: non-prose skipped: OK"
  else
    ok=1; echo "self-test: non-prose was not skipped: FAIL"
  fi

  run_check >/dev/null 2>&1
  if [ "$?" -eq 0 ]; then
    echo "self-test: no arguments is a no-op: OK"
  else
    ok=1; echo "self-test: no arguments did not exit 0: FAIL"
  fi

  local pattern dead=0 count=0
  while IFS= read -r pattern; do
    [ -z "$pattern" ] && continue
    count=$((count + 1))
    # shellcheck disable=SC2086
    if ! compgen -G "$REPO_ROOT/$pattern" >/dev/null 2>&1; then
      ok=1; dead=$((dead + 1))
      echo "self-test: exempt pattern matches nothing: $pattern: FAIL"
    fi
  done <<EOF
$(read_exempt_patterns)
EOF
  if [ "$dead" -eq 0 ] && [ "$count" -gt 0 ]; then
    echo "self-test: all $count exempt patterns still match a real file: OK"
  elif [ "$count" -eq 0 ]; then
    echo "self-test: no exempt patterns loaded from $EXEMPT_FILE: FAIL"; ok=1
  fi

  if is_exempt "CODE_OF_CONDUCT.md" && ! is_exempt "README.md"; then
    echo "self-test: exemption applies to the listed path and not others: OK"
  else
    ok=1; echo "self-test: exemption matching is wrong: FAIL"
  fi

  if [ "$ok" -eq 0 ]; then
    echo "self-test: PASS"
  else
    echo "self-test: FAIL"
  fi
  return "$ok"
}

if [ "${1:-}" = "--self-test" ]; then
  self_test
  exit $?
fi

run_check "$@"
exit $?
