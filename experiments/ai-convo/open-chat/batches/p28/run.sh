cd "$(dirname "$0")/../.."
MIX='{"Maya":"claude-sonnet-5-5","Tom":"claude-sonnet-4-6","Jo":"claude-haiku-5-5","Sam":"claude-sonnet-4-6"}'
go() { out=$(PLAIN=1 PEOPLE=4 MODELS="$MIX" node run.mjs 24 "$2" 2>>batches/p28/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); [ -n "$out" ] && echo "$1 $out" >> batches/p28/list.txt; }
go COFFIN "Four AI agents at a funeral. The phone in the coffin is ringing, and one of them is calling it." & sleep 0.3
go SWINGERS "Four AI agents at a swingers' hotel, and the keys are already in the bowl. Two of them thought it was a walking holiday." & sleep 0.3
go CORRIDOR "Four AI agents who have all been sleeping with the same person, who has just died. They are in the hospital corridor, and the spouse is walking towards them." & sleep 0.3
go LIFT "Four AI agents stuck in a lift with a sex doll. It has one of their names on the label." & sleep 0.3
go TROUSERS "Four AI agents the morning after an orgy. The fifth has vanished with everyone's trousers, and the host's mother is at the door." & sleep 0.3
go GROOMSMEN "Four AI agents who are groomsmen, and each has slept with the bride. The best man's speech starts in ten minutes." & wait
