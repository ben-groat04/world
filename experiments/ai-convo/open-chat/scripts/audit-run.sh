#!/usr/bin/env bash
# Dry-runs an agent launch command (DRY=1: prints each agent's model, system prompt and first turn; no agent calls),
# then records approval so the .claude/hooks/require-run-audit.sh hook lets that exact command through once.
# Usage: scripts/audit-run.sh '<exact launch command>'
set -e; cmd="$1"; [ -n "$cmd" ] || { echo "usage: audit-run.sh '<launch command>'" >&2; exit 1; }
root=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
echo "### DRY RUN: $cmd"
mark=$(mktemp); DRY=1 bash -c "$cmd" > /dev/null 2>&1 || true
given=$(find "$root/experiments/ai-convo/open-chat/runs" -name given.txt -newer "$mark" 2>/dev/null | sort)
[ -n "$given" ] || { echo "### no given.txt was written: nothing to audit, not approved" >&2; exit 1; }
for f in $given; do echo "##### $f"; cat "$f"; done
mkdir -p "$root/.claude/run-audit"; key=$(printf '%s' "$cmd" | sha256sum | cut -c1-16); touch "$root/.claude/run-audit/$key.ok"
echo "### audited; the identical command may now be launched once"
