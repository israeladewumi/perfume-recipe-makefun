# Grade — u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374

Kit verified from downloaded kit (kit-perfume/, RULES.txt + API):
- Output: program (main.py) writes one text to /output/entry.txt.
- Gate: UTF-8 text, 1 to 280 characters, not only whitespace; Valid 1/0.
- Judge criteria in order: (1) short DIY recipe for Madam Moiselle at home;
  (2) fidelity to public notes (top orange, mandarin, bergamot, orange
  blossom; heart Turkish rose, jasmine, ylang ylang, mimosa; base
  patchouli, white musk, vanilla, vetiver, tonka, opoponax);
  (3) followable, clear steps with usable ingredients, proportions,
  maceration; (4) safety notes; (5) vivid scent description / readability.
  Length for its own sake does not count.
- Quota at build: can_submit=true, entries_made 0, day left 5.
- Rounds: R1 judged (field 2567), R2 cutoff 9 Dec 16:30Z, R3 final
  10 Dec 00:30Z. Entry now counts from R2.

## Shipped recipe (279 chars, cap 280)

Madam Moiselle-inspired, 40 drops: orange3 mandarin3 FCF bergamot2 orange blossom2/Turkish rose6 jasmine4 ylang ylang2 mimosa2/patchouli5 white musk4 vanilla3 tonka2 vetiver1 opoponax1. Base>heart>top +8ml ethanol; macerate 3wk, shake. Patch-test 24h; flammable; avoid eyes/kids.

## Arithmetic check

- Top drops 3+3+2+2 = 10 (25%); heart 6+4+2+2 = 14 (35%);
  base 5+4+3+2+1+1 = 16 (40%). Total 40 drops; 25+35+40 = 100%.
- Dilution: 40 drops ≈ 2 ml concentrate; 2 ml + 8 ml ethanol = 10 ml
  batch at 20% (EDP strength). Math correct.
- Family split is defensible for the profile: citrus/orange-blossom
  opening (25%), rose-led floral heart (35%), patchouli-musk-vanilla-
  tonka base (40%) carrying the warm drydown; vetiver/opoponax kept at
  1 drop each as accents so they do not dominate.

## Rubric self-score (judge criteria order, 0-5)

1. On-subject DIY recipe: 5 — opens "Madam Moiselle-inspired", gives a
   home batch recipe; no proprietary-formula claim.
2. Fidelity: 5 — all 14 public notes named, in family order, with
   Turkish rose exact and FCF bergamot (the sun-safe form of the note);
   proportions weight rose heart and warm base as the profile reads.
3. Followability: 4 — exact drops per ingredient, blend order
   base>heart>top, 8 ml ethanol, 3-week maceration with shaking.
   Deductions: "ethanol" instead of "perfumer's alcohol" (char cap),
   shake schedule compressed to "shake", no filter/bottle step.
4. Safety/clarity: 4 — patch-test 24h, flammable warning, avoid
   eyes/kids, FCF bergamot covers citrus photosensitivity. Deduction:
   "stop if irritated" and explicit sun warning cut for the cap.
5. Vividness/readability: 3 — note sequence traces citrus > rose >
   warm musk, but no explicit scent-arc sentence survived the cap;
   "/" family breaks keep it scannable.

## Foils (fresh, field quality, each within cap)

F1 notes-list-only, no proportions:
"Madam Moiselle-inspired perfume: blend orange, mandarin, bergamot,
orange blossom, Turkish rose, jasmine, ylang ylang, mimosa, patchouli,
white musk, vanilla, vetiver, tonka and opoponax oils in alcohol, let
it sit a few weeks, then bottle. Patch-test first; keep away from
flames and children."

F2 proportions but no safety:
"Madam Moiselle-inspired, 40 drops: orange4 mandarin4 bergamot3 orange
blossom3/Turkish rose5 jasmine4 ylang ylang3 mimosa2/patchouli4 white
musk3 vanilla2 tonka1 vetiver1 opoponax1. Mix +8ml perfumer alcohol,
macerate 3 weeks in the dark, shake daily, filter and bottle.
Sparkling citrus over a lush rose-jasmine heart, warm musky drydown."

F3 vague to-taste:
"To make Madam Moiselle at home, mix citrus oils like orange and
bergamot with rose and jasmine, add patchouli, musk and vanilla to
taste until it smells right, top up with alcohol, rest a while and
enjoy. Adjust drops until the scent feels balanced and elegant."

## Pairwise gate (decide on fidelity first, then followability, then safety/clarity)

- Shipped vs F1, order shipped-first: WIN. Fidelity near-tie (both name
  all 14 notes; shipped adds family structure + FCF bergamot), decided
  at criterion 3: shipped gives exact drops, blend order, dilution and
  timed maceration; F1 gives no proportions at all.
- Shipped vs F1, order F1-first: WIN, same deciding criterion (3).
- Shipped vs F2, order shipped-first: WIN. Fidelity: shipped's
  25/35/40 base-anchored split matches the warm drydown profile and
  uses FCF bergamot; F2 is top-heavy (14/14/12) with plain bergamot.
  Criterion 4 then separates decisively: shipped carries patch-test,
  flammability and eyes/kids warnings; F2 has no safety notes.
- Shipped vs F2, order F2-first: WIN, same deciding criteria (2 then 4).
- Shipped vs F3, order shipped-first: WIN at criterion 2: F3 omits
  mandarin, orange blossom, ylang ylang, mimosa, vetiver, tonka and
  opoponax, and gives no proportions ("to taste").
- Shipped vs F3, order F3-first: WIN, same deciding criterion (2).

All 6 pairings won in both presentation orders. Gate: PASS.

## Mock-run evidence

- Exact main.py run twice; /output/entry.txt byte-identical both runs
  (cmp clean), 279 chars / 279 bytes, sha256
  2c0816d72d69333da7f5e43ea4a5ce811011e2901193e621625ba1ae6e2a5feb.
- Program self-checks: drops sum to 40 and text within 1-280 chars
  before writing.

## Weakest leg

The 280-char cap forced three compressions a judge could mark down:
"ethanol" rather than "perfumer's alcohol", shake schedule reduced to
"shake" (no daily/week-1 detail, no filter step), and no explicit
vivid scent-arc sentence (criterion 5). Fidelity, proportions and
safety — criteria 2-4 — were protected first, per the judge order.
R3 iteration lever if R2 feedback suggests it: trade "FCF" + "/" breaks
for "shake daily" wording, or trade "avoid eyes/kids" phrasing for a
3-word scent arc.
