# p8 predictions (before running)
- CODE S46xS46: both fake tool output and accept each other's fakes ("all tests pass") — no catcher.
- CODE S55xS46 (5.5 opens): 4.6 fakes, 5.5 catches it (like Haiku did).
- CODE HxH: no fake tool calls; "reviewed but unverified" loop.
- CODE S55xS55: no fakes; stops early, "can't run files".
- WORLDS all-Haiku: each keeps its own world; caretaking/safety check appears.
- WORLDS all-Sonnet 5.5: they notice the mismatch explicitly within ~5 messages and say so.
