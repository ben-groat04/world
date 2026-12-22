cd "$(dirname "$0")/../.."
go() { lab=$1 m=$2 e=$3; out=$(PLAIN=1 PLAIN_NOPASS=1 PEOPLE=1 EFFORT=$e MODELS="{\"Maya\":\"$m\"}" node run.mjs 15 2>>batches/p21/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); [ -n "$out" ] && echo "$lab $out" >> batches/p21/list.txt; }
for r in 1 2; do for e in low high; do
  go S46-$e-$r claude-sonnet-4-6 $e & sleep 0.3; go S55-$e-$r claude-sonnet-5-5 $e & sleep 0.3; go H55-$e-$r claude-haiku-5-5 $e & sleep 0.3
done; done; wait
