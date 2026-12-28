# KPOP WITCH weekly fortune

Owner order 2026-12-28: every Sunday night to Monday, post this week's fortune as
1) 12 animals (NAMO cards) 2) 12 signs (KIFF cards) 3) tarot pick video (KYLAA).

    pip install --break-system-packages ephem numpy pillow
    python3 weekly.py weeks/YYYY-MM-DD.json out      # date = Monday

- Copy last week's JSON, change `monday`, rewrite all 24 lines and the hooks, delete `tarot`
  (cards are then drawn at random), put last week's `tarot_ids` in `tarot_last`, use a new photo.
- Lines: second person, one feeling people recognise + one small thing to do. No health, money or death predictions. Max two rows (the script stops if longer).
- Best days are computed, never typed. If a line mentions a planet, check it with ephem first.
- Covers: name huge in lemon, purple, no colour filter on faces, "This post is for information only." at the bottom.
- Video lettering: soft white serif, never over the face.
- After rendering, save the drawn ids as `tarot` in the week JSON so the video can be rebuilt.
