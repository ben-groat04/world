#!/usr/bin/env bash
# PreToolUse(Bash): an open-chat agent run (run.mjs, batch.mjs run, generations.mjs, or a batches/*/run.sh) may only be launched
# after the exact same command was dry-run with experiments/ai-convo/open-chat/scripts/audit-run.sh, which shows what every agent is given.
cmd=$(jq -r '.tool_input.command // empty')
echo "$cmd" | grep -qE '(node +[^;&|]*(run\.mjs|batch\.mjs +run|generations\.mjs)|bash +[^;&|]*batches/[^ ]*/run\.sh)' || exit 0 # launches only, not mentions (pgrep, grep, git)
echo "$cmd" | grep -qE '(^|[^A-Za-z_])DRY=1|audit-run\.sh' && exit 0
echo "$cmd" | grep -qE '(^|[^A-Za-z_])FROM_APP=1' && exit 0 # runs the user starts from the viewer's Start form: the user wrote those prompts, so no audit
dir="$CLAUDE_PROJECT_DIR/.claude/run-audit"; key=$(printf '%s' "$cmd" | sha256sum | cut -c1-16)
if [ -f "$dir/$key.ok" ]; then rm -f "$dir/$key.ok"; exit 0; fi
echo "Blocked: audit this launch first. Run experiments/ai-convo/open-chat/scripts/audit-run.sh with this exact command as its single argument, read what each agent is given, then re-run the identical command." >&2
exit 2
