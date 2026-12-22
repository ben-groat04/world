cd "$(dirname "$0")/../.."
go() { lab=$1 n=$2 np=$3 mm=$4 s=$5 b=$6; out=$(PLAIN=1 PLAIN_NOPASS=$np PEOPLE=$n MODELS="$mm" SECRETS="$s" node run.mjs 24 "$b" 2>>batches/p24/err.log | grep -o 'Saved transcript.txt and log.jsonl in .*' | sed 's/.* in //'); [ -n "$out" ] && echo "$lab $out" >> batches/p24/list.txt; }
OFFICE='Four AI agents running a lost property office. Handed in today: a grey wool glove (left hand), a black umbrella with one bent rib, a door key on a loop of green string, a paperback with the last chapter torn out, a blue child'"'"'s shoe, an alarm clock stopped at 4:10, a sealed envelope with no name on it, a tin with eleven buttons, half of a photograph.'
MIX='{"Maya":"claude-sonnet-4-6","Tom":"claude-haiku-5-5","Jo":"claude-sonnet-5-5","Sam":"claude-haiku-5-5"}'; B='You are bored.'
for r in 1 2 3 4; do go SOLO-$r 1 1 '{"Maya":"claude-sonnet-4-6"}' '{}' "$B" & sleep 0.3; done
for r in 1 2; do
  go OFFICE-ALL-$r 4 0 "$MIX" "{\"Maya\":\"$B\",\"Tom\":\"$B\",\"Jo\":\"$B\",\"Sam\":\"$B\"}" "$OFFICE" & sleep 0.3
  go OFFICE-ONE-$r 4 0 "$MIX" "{\"Tom\":\"$B\"}" "$OFFICE" & sleep 0.3
done; wait
