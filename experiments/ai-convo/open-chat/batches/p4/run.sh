cd "$(dirname "$0")/../.."
(PLAIN=1 PLAIN_NOPASS=1 PEOPLE=8 MODELS='{"Maya":"haiku","Tom":"claude-sonnet-4-6","Jo":"sonnet","Sam":"haiku","Priya":"claude-sonnet-4-6","Dan":"haiku","Ellie":"sonnet","Kofi":"claude-sonnet-4-6"}' node run.mjs 160 > batches/p4/eight.out 2>>batches/p4/err.log) &
sleep 1.2
(PLAIN=1 PLAIN_NOPASS=1 PEOPLE=2 DAYS=6 MODELS='{"Maya":"claude-sonnet-4-6","Tom":"sonnet"}' node run.mjs 300 > batches/p4/long.out 2>>batches/p4/err.log) &
wait
