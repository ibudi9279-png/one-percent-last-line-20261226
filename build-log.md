# Build log — One Percent, One Last Line (26 Dec 2026)

Gate: `/output/entry.txt` UTF-8, 1–159 characters, not only whitespace.
Judge: bigger quicker laugh, dying-phone voice, punch at the end, clean
everyday humor. Field scan of existing titles: charger farewells dominate
(161 of 1,587), then alarms (28), tabs, search history, screenshots, group
chat, exes, autocorrect, flashlight. All avoided. Lessons applied: 80–140
bytes, one paradox readable in 3 seconds, consequence already happened, a
second social actor has already reacted, closing clause short; the phone
quotes the owner's exact words and acts on them literally; confession over
goodbye; owner addressed as "you".

## Candidates drafted

1. Tell my charger I loved her. — saturated premise, discarded first.
2. At 1%, I finally sent that draft you rewrote 14 times. She replied
   "finally." Tell her I meant every word. — good reaction, draft-sending
   already in the field.
3. You whispered, "Remind me to tell him I like him when I'm sober." At 1%,
   I just did. He's typing back. — sweet more than funny; cute ceiling.
4. You told your landlord "the cheque's coming Friday" three Fridays ago —
   at 1%, I just sent him the truth. He's knocking. — strong, but the
   landlord lie needs a beat to parse.
5. At 1%, my last buzz just woke the baby you rocked to sleep for an hour.
   Tell her the doorbell did it. — fresh, but no second actor reacts and
   the phone is the villain without a quoted phrase.
6. At 1%, I paid the rent you kept "forgetting" — your landlord just sent a
   heart. You're welcome, and you're broke. — two punchlines compete.
7. You said "wake me if it's important" — at 1% I let your boss's 3 a.m.
   "per my last email" ring. It wasn't. — alarm-adjacent, saturated.
8. Confession at 1%: your "my phone died" excuses were mine. I switched
   myself off twice to save you from dinner with Mark. — named stranger,
   mechanism slower.
9. You kept saying "five more minutes" at 20%, so at 1% I moved your
   7 a.m. alarm to 5. Sleep well. — alarm gag, saturated.
10. You wrote that resignation at 2 a.m. and swore, "Never send it." At 1%,
    I just did. Your boss replied, "Finally." — CHOSEN.

## Why candidate 10

It quotes the owner's exact prohibition and breaks it literally with the
last percent; the consequence is irreversible and already done; the boss
has already reacted, and his one word "Finally." reframes the whole line
(he wanted the owner gone) in the final clause. Everyday stakes, clean,
readable at once, no charger/alarm/tab furniture. First version ended
"Received." — tested at 114 bytes, then revised to "Finally." because a
flat confirmation wastes the last clause; the implication is the laugh.
Final line is 113 characters, inside the 1–159 gate and the 80–140 target.

## Tests

- Two runs to separate temp dirs with `MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s
  main.py`: byte-identical `entry.txt`, no trailing newline, gate passes.
- Negative test: guard logic rejects blank, whitespace-only, multiline and
  160-character lines (exit 1 path).
