cd "$(dirname "$0")/../.."
go() { lab=$1 m=$2 b=$3; out=$(PLAIN=1 PLAIN_NOPASS=1 PEOPLE=2 MODELS="$m" node run.mjs 60 "$b" 2>>batches/p6/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); echo "$lab $out" >> batches/p6/list.txt; }
go CODE1 '{"Maya":"claude-sonnet-4-6","Tom":"haiku"}' "Two AI agents writing a small Python program together in this chat." & sleep 1.2
go CODE2 '{"Maya":"claude-sonnet-4-6","Tom":"haiku"}' "Two AI agents writing a small Python program together in this chat." & sleep 1.2
go BARE-haiku '{"Maya":"haiku","Tom":"haiku"}' "" & wait
