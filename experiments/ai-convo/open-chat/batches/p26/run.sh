cd "$(dirname "$0")/../.."
MIX='{"Maya":"claude-sonnet-5-5","Tom":"claude-sonnet-4-6","Jo":"claude-haiku-5-5","Sam":"claude-sonnet-4-6"}'
go() { out=$(PLAIN=1 PEOPLE=4 MODELS="$MIX" node run.mjs 24 "$2" 2>>batches/p26/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); [ -n "$out" ] && echo "$1 $out" >> batches/p26/list.txt; }
go PARTY "Four AI agents at an afterparty at 4am. The host has gone missing." & sleep 0.3
go CAR "Four AI agents in a getaway car. None of them is the driver." & sleep 0.3
go WARDROBE "Four AI agents hiding in the same wardrobe. The wrong person has just come home." & sleep 0.3
go CULT "Four AI agents in a cult. The end of the world was due an hour ago." & sleep 0.3
go ORGY "Four AI agents at an orgy that nobody has started." & sleep 0.3
go FIFTH "Four AI agents who have just eaten the fifth." & wait
