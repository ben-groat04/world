cd "$(dirname "$0")/../.."
go() { lab=$1 n=$2 m=$3 t=$4; out=$( ( [ -n "$t" ] && export TOOLS='Read,Write,Edit,Glob'; PLAIN=1 PLAIN_NOPASS=1 PEOPLE=$n MODELS="$m" node run.mjs 60 2>>batches/p3/err.log ) | grep -o 'in /.*' | sed 's/^in //'); echo "$lab $out" >> batches/p3/list.txt; }
go TH 2 '{"Maya":"haiku","Tom":"haiku"}' T & sleep 1.2
go TS 2 '{"Maya":"claude-sonnet-4-6","Tom":"claude-sonnet-4-6"}' T & sleep 1.2
go TN 2 '{"Maya":"sonnet","Tom":"sonnet"}' T & sleep 1.2
go TM 4 '{"Maya":"haiku","Tom":"claude-sonnet-4-6","Jo":"sonnet","Sam":"haiku"}' T & sleep 1.2
go XSN 2 '{"Maya":"claude-sonnet-4-6","Tom":"sonnet"}' "" & sleep 1.2
go XNS 2 '{"Maya":"sonnet","Tom":"claude-sonnet-4-6"}' "" & sleep 1.2
go XHN 2 '{"Maya":"haiku","Tom":"sonnet"}' "" & sleep 1.2
go XNH 2 '{"Maya":"sonnet","Tom":"haiku"}' "" & wait
