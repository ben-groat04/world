cd "$(dirname "$0")/../.."
go() { lab=$1 n=$2 m=$3 t=$4; out=$( ( [ -n "$t" ] && export TOOLS='Read,Write,Edit,Glob'; PLAIN=1 PEOPLE=$n MODELS="$m" node run.mjs 60 2>>batches/p1/err.log ) | grep -o 'in /.*' | sed 's/^in //'); echo "$lab $out" >> batches/p1/list.txt; }
for s in 1 2; do for t in "" T; do
 go H2$t$s 2 '{"Maya":"haiku","Tom":"haiku"}' "$t" & sleep 1.2
 go S2$t$s 2 '{"Maya":"claude-sonnet-4-6","Tom":"claude-sonnet-4-6"}' "$t" & sleep 1.2
 go N2$t$s 2 '{"Maya":"sonnet","Tom":"sonnet"}' "$t" & sleep 1.2
 go M4$t$s 4 '{"Maya":"haiku","Tom":"claude-sonnet-4-6","Jo":"sonnet","Sam":"haiku"}' "$t" & sleep 1.2
done; done; wait
