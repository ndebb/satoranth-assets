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
- Tarot reel (owner, 2026-12-28): KYLAA moves, blinks and smiles, candles sway, time to pick; smoke cut; typed notice "have you picked your number? now, your card appears."; 5-4-3-2-1; each card turns big with its number, name and upright/reversed (reversed cards are shown upside down); last screen "your answer is in the comments". The meanings are not in the video.
- `tarot_rev` is drawn at random with the cards (0 upright, 1 reversed). Meanings follow the orientation: `tarot_text.py`, printed to `facts.json` as `readings`.
- Meanings go in the first comment (Instagram up to 2,200, TikTok up to 150 characters) and in the first reply on X and Threads (`descendants`), so schedule three separate posts.
- `tarot_cards/`: Visconti-Sforza deck, c. 1450, public domain, Wikimedia Commons via github.com/mixvlad/TarotCards. Never use the 1971 U.S. Games Rider deck.
- A new KYLAA photo needs its own `motion` and `badges` numbers in the JSON. Test with `python3 tarot_reel.py week.json t 1.45,1.55,3,9` and look at the eyes.
- After rendering, save the drawn ids as `tarot` in the week JSON so the video can be rebuilt.
- `card_back.png` is the approved KPOP WITCH card back (clock, moon and stars). The owner chose it on 2026-12-28; do not draw another one.
- `kylaa_lesson.py` makes the KYLAA single-card posts. Art is the 1909 Pamela Colman Smith printing (public domain, Wikimedia Commons). The Lovers is cropped above the nude figures.
