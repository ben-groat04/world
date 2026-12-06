# Contaminated runs (do not cite as model behaviour)

Everything in these batches went through casting and harness additions the user asked to keep out:
- x1-x9, chains A-F, writer-runs from this session: casting restated the brief several times per agent (role, setting, knows, life), added a generated "how you write" line and an opener cue written by the casting call (e.g. "Greets Bo and asks what they would like to talk about"); x1-x4 also showed weekday/clock stamps; people casts also had life updates and the rewrite pass.
- Findings from them (caretaking, agree-and-stop, fake tool runs, covert steering, name-fight loops, culture decay) may be artefacts of that scaffolding. Re-test in PLAIN mode before relying on any of them.

Also contaminated: p1-p4 (PLAIN mode before strict turns). The relay split each reply into several messages at blank lines, and the human story-clock scheduler let an agent look twice in a row, so agents answered their own questions (e.g. runs/2026-12-06T08-45-21-998Z msgs 12 and 36). p4 was stopped part-way.

Clean runs start once PLAIN mode posts one reply as one message with strict turns (run.mjs plainRun), and every launch is dry-run audited (.claude/hooks/require-run-audit.sh).
