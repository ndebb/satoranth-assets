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
- Tarot reel (owner, 2026-12-28): KYLAA moves mysteriously and gives time to pick, smoke cut, "did you pick one?", public-domain cards turn over, "your answer is in the comments". Never show the meanings in the video.
- Meanings go in the first comment (Instagram up to 2,200, TikTok up to 150 characters) and in the first reply on X and Threads (`descendants`), so schedule three separate posts.
- `tarot_cards/`: Visconti-Sforza deck, c. 1450, public domain, Wikimedia Commons via github.com/mixvlad/TarotCards. Never use the 1971 U.S. Games Rider deck.
- A new KYLAA photo needs its own `motion` and `badges` numbers in the JSON. Test with `python3 tarot_reel.py week.json t 1.45,1.55,3,9` and look at the eyes.
- After rendering, save the drawn ids as `tarot` in the week JSON so the video can be rebuilt.
