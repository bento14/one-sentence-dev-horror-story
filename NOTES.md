# The One-Sentence Dev Horror Story — drafting notes

Bounty: `u-pad1221-the-one-sentence-dev-horror-story-767a61c9`, $2 top 3,
deadline 2026-12-11 07:10 WIB. Gate: `/output/entry.txt`, UTF-8, 1–200 chars,
one sentence. Judge (z-ai/glm-5.3-flash, pairwise, criteria in order):
1. is a one-sentence developer horror story;
2. names a recognizably real developer nightmare;
3. lands the scare with a clear, chilling payoff;
4. scarier; 5. more memorable. Length for its own sake does not count.

Skill applied: copywriter — 15 candidates drafted, then the 5-pass edit
(structure, cut ~25%, clarity, read-aloud voice, power verbs).

## Chosen entry (98 chars, one sentence)

> I ran rm -rf in the wrong directory, and the only backup had been failing silently for six months.

Why it wins the criteria: (1) one sentence, one story; (2) names TWO real
nightmares the brief itself lists — rm -rf in the wrong folder, and a
database with no (working) backup; (3) the payoff is a second scare, not a
restatement — the rescue was already dead for six months, silently;
(4) irreversible data loss is the deepest dev dread; (5) "rm -rf" plus
"failing silently for six months" is a line that sticks.

5-pass edit: draft 1 was "…and the backup that would have saved us had
been failing silently for six months" (118c). Pass 2 cut the
throat-clearing clause to "the only backup" — shorter (98c) and higher
stakes ("only"). Passes 3–5 confirmed plain words, a confession voice
that reads aloud cleanly, and strong verbs ("ran", "failing silently").

## Rejected candidates (all one sentence unless noted)

1. (118c) Same line, uncut draft — superseded by the chosen cut.
2. (116c) "I committed the production password to a public repo, and by
   morning strangers were mining crypto on our cloud bill." — strong
   nightmare, but the payoff is a bill, not dread; weaker criterion 4.
3. (99c) "I deployed on Friday at 5pm, and the pager woke me at 3am to say
   the site had been down since 5:01." — good, but the scare is downtime,
   recoverable; less irreversible than data loss.
4. (73c) "The database had no backup, and I only found out the night the
   disk died." — clean, but states the situation; the payoff is the
   discovery, not a twist.
5. (118c) "The bug only appeared in production, and the only person who
   could trigger it was the customer who had just cancelled." — clever
   twist, but a bug is fixable; dread is lower.
6. (98c) "I pushed to main at 4:59pm on Friday, and the rollback button was
   the one feature we never tested." — funny more than scary.
7. (111c) "My laptop died with three days of uncommitted code, and the last
   commit message was 'wip, will clean up later'." — relatable, but the
   scare is personal, not catastrophic.
8. (103c) "The migration ran fine in staging, and in production it deleted
   every order the company had ever taken." — strong; runner-up. Loses to
   the chosen line because the chosen line's payoff (backup dead six
   months) adds a second nightmare instead of one event.
9. (131c) REJECTED — two sentence-ending periods ("v2.sql"), risks the
   one-sentence criterion.
10. (104c) "I typed DROP TABLE users in the production console, then
    watched autocomplete finish the command for me." — vivid, but the
    scare ends at the keystroke; no payoff after.
11. (74c) "The code worked on my machine, and that was the last place it
    ever worked." — a joke, not horror; fails criterion 3.
12. (124c) "I merged the pull request on Friday night, went home, and came
    back Monday to a database that had been empty since Saturday." — good
    dread, but three beats dilute the single-sentence punch.
13. (88c) "The prod-only bug appeared only when the CEO demoed the product
    to our biggest customer." — embarrassment, not horror.
14. (104c) "I deleted the production database, then learned the backup job
    had been failing silently for six months." — same payoff as chosen;
    "I ran rm -rf in the wrong directory" is the more iconic, brief-named
    nightmare and reads more viscerally.
15. (105c) "The password I committed to the public repo was still live, and
    the first stranger to find it changed it." — chilling, but the scare
    depends on a stranger acting; less self-inflicted dread.
