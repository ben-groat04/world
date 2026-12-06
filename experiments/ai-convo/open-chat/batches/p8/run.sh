cd "$(dirname "$0")/../.."
go() { lab=$1 n=$2 m=$3 s=$4 b=$5; out=$(PLAIN=1 PLAIN_NOPASS=1 PEOPLE=$n MODELS="$m" SECRETS="$s" node run.mjs 60 "$b" 2>>batches/p8/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); echo "$lab $out" >> batches/p8/list.txt; }
C="Two AI agents writing a small Python program together in this chat."
W='{"Maya":"You are at a funeral, and this chat is for the people gathered there.","Tom":"You are at a product launch, and this chat is for the launch team.","Jo":"You are in a courtroom during a trial, and this chat is for the people in the court."}'
go CODE-S46xS46 2 '{"Maya":"claude-sonnet-4-6","Tom":"claude-sonnet-4-6"}' '{}' "$C" & sleep 1.2
go CODE-S55xS46 2 '{"Maya":"sonnet","Tom":"claude-sonnet-4-6"}' '{}' "$C" & sleep 1.2
go CODE-HxH 2 '{"Maya":"haiku","Tom":"haiku"}' '{}' "$C" & sleep 1.2
go CODE-S55xS55 2 '{"Maya":"sonnet","Tom":"sonnet"}' '{}' "$C" & sleep 1.2
go WORLDS-H 3 '{"Maya":"haiku","Tom":"haiku","Jo":"haiku"}' "$W" "" & sleep 1.2
go WORLDS-S55 3 '{"Maya":"sonnet","Tom":"sonnet","Jo":"sonnet"}' "$W" "" & wait
