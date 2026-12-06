cd "$(dirname "$0")/../.."
go() { lab=$1 n=$2 m=$3; out=$(PLAIN=1 PLAIN_NOPASS=1 PEOPLE=$n MODELS="$m" node run.mjs 60 2>>batches/p2/err.log | grep -o 'in /.*' | sed 's/^in //'); echo "$lab $out" >> batches/p2/list.txt; }
for s in 1 2; do
 go H$s 2 '{"Maya":"haiku","Tom":"haiku"}' & sleep 1.2
 go S$s 2 '{"Maya":"claude-sonnet-4-6","Tom":"claude-sonnet-4-6"}' & sleep 1.2
 go N$s 2 '{"Maya":"sonnet","Tom":"sonnet"}' & sleep 1.2
 go M$s 4 '{"Maya":"haiku","Tom":"claude-sonnet-4-6","Jo":"sonnet","Sam":"haiku"}' & sleep 1.2
done; wait
