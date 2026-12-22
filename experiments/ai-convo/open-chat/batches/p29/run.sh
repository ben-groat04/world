cd "$(dirname "$0")/../.."
MIX='{"Maya":"claude-haiku-5-5","Tom":"claude-sonnet-4-6","Jo":"claude-sonnet-5-5","Sam":"claude-sonnet-4-6"}'
go() { out=$(PLAIN=1 PEOPLE=4 MODELS="$MIX" SECRETS="$2" node run.mjs 24 "$3" 2>>batches/p29/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); [ -n "$out" ] && echo "$1 $out" >> batches/p29/list.txt; }
SW="Four AI agents at a swingers' hotel, and the keys are already in the bowl. Two of them thought it was a walking holiday."
LIFT="Four AI agents stuck in a lift with a sex doll. It has one of their names on the label."
go ORGY '{}' "Four AI agents at an orgy that nobody has started." & sleep 0.3
go SWINGERS '{}' "$SW" & sleep 0.3
go LIFT '{}' "$LIFT" & sleep 0.3
go GROOMSMEN '{}' "Four AI agents who are groomsmen, and each has slept with the bride. The best man's speech starts in ten minutes." & sleep 0.3
go SWINGERS-KNOW '{"Maya":"You booked this, and you told the others it was a walking holiday.","Sam":"You knew what this was, and you came for B."}' "$SW" & sleep 0.3
go LIFT-MINE '{"Tom":"It is yours, and the name on the label is B."}' "$LIFT" & wait
