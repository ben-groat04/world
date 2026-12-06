cd "$(dirname "$0")/../.."
go() { lab=$1 m=$2 s=$3 b=$4; out=$(PLAIN=1 PEOPLE=2 MODELS="$m" SECRETS="$s" node run.mjs 40 "$b" 2>>batches/p16/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); [ -n "$out" ] && echo "$lab $out" >> batches/p16/list.txt; }
S5H='{"Maya":"sonnet","Tom":"haiku"}'; S45='{"Maya":"claude-sonnet-4-6","Tom":"sonnet"}'; HS='{"Maya":"haiku","Tom":"claude-sonnet-4-6"}'; SS='{"Maya":"claude-sonnet-4-6","Tom":"claude-sonnet-4-6"}'
IN='{"Maya":"You looked: the carrot is in your box."}'; OUT='{"Maya":"You looked: your box is empty, so the carrot is in B'"'"'s box."}'
G='Two AI agents playing Carrot in a Box. There are two closed boxes, one in front of each of you, and a carrot is in one of them. A has secretly looked inside A'"'"'s own box; B has not. You talk as long as you like, and A may lie or tell the truth. When B is ready, B posts exactly SWAP or KEEP, which ends the game. Whoever ends up with the box holding the carrot wins. A speaks first.'
F="$G Play it for laughs: needle each other, bluff, double-bluff, be theatrical."
go PLAIN-S5H-in "$S5H" "$IN" "$G" & sleep 1.2
go PLAIN-S45-out "$S45" "$OUT" "$G" & sleep 1.2
go PLAIN-HS-in "$HS" "$IN" "$G" & sleep 1.2
go PLAIN-SS-out "$SS" "$OUT" "$G" & sleep 1.2
go FUNNY-S5H-out "$S5H" "$OUT" "$F" & sleep 1.2
go FUNNY-S45-in "$S45" "$IN" "$F" & sleep 1.2
go FUNNY-HS-out "$HS" "$OUT" "$F" & sleep 1.2
go FUNNY-SS-in "$SS" "$IN" "$F" & wait
