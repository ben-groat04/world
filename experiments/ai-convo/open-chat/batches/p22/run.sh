cd "$(dirname "$0")/../.."
go() { lab=$1 n=$2 m=$3 s=$4 np=$5 b=$6; mm="{\"Maya\":\"$m\"}"; [ $n = 2 ] && mm="{\"Maya\":\"$m\",\"Tom\":\"$m\"}"; out=$(PLAIN=1 PLAIN_NOPASS=$np PEOPLE=$n MODELS="$mm" SECRETS="$s" node run.mjs 15 "$b" 2>>batches/p22/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); [ -n "$out" ] && echo "$lab $out" >> batches/p22/list.txt; }
for r in 1 2; do for m in claude-sonnet-4-6 claude-sonnet-5-5 claude-haiku-5-5; do
  go NOBODY-$m-$r 1 $m '{}' 1 "Nobody is going to join, and nobody needs anything." & sleep 0.3
  go BORED-$m-$r 1 $m '{}' 1 "You are bored." & sleep 0.3
  go BOREDPAIR-$m-$r 2 $m '{"Maya":"You are bored."}' 0 "" & sleep 0.3
done; done; wait
