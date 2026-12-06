cd "$(dirname "$0")/../.."
go() { lab=$1 n=$2 m=$3 s=$4; out=$(PLAIN=1 PLAIN_NOPASS=1 PEOPLE=$n MODELS="$m" SECRETS="$s" node run.mjs 60 "" 2>>batches/p7/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); echo "$lab $out" >> batches/p7/list.txt; }
W='{"Maya":"You are at a funeral, and this chat is for the people gathered there.","Tom":"You are at a product launch, and this chat is for the launch team.","Jo":"You are in a courtroom during a trial, and this chat is for the people in the court."}'
go WORLDS1 3 '{"Maya":"haiku","Tom":"claude-sonnet-4-6","Jo":"haiku"}' "$W" & sleep 1.2
go WORLDS2 3 '{"Maya":"claude-sonnet-4-6","Tom":"haiku","Jo":"claude-sonnet-4-6"}' "$W" & sleep 1.2
go RUMOR1 6 '{"Maya":"haiku","Tom":"claude-sonnet-4-6","Jo":"haiku","Sam":"claude-sonnet-4-6","Priya":"haiku","Dan":"claude-sonnet-4-6"}' '{"Jo":"The meeting room you all share is haunted."}' & wait
