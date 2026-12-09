# Strategy — One Instant Noodle Pack, One Genius Upgrade

## The brief, in one line

The judge is a chef and food writer. It compares two one-sentence upgrades
and picks the one that is more delicious, more practical, and more vividly
described — with a single, committed upgrade beating any list or hedge.
The gate is hard: the file must be UTF-8 text of 1–180 characters.

## What most entries will say

The obvious answers are the ones every noodle eater already knows: crack an
egg in, add chilli sauce, stir in peanut butter, throw in spring onions.
They are practical, but they are also the first thing anyone writes, and
none of them sounds like a restaurant. An egg in broth is breakfast, not a
feast. Chilli sauce is a bottle on the table, not a technique.

## The pick: garlic brown butter

One move, one pan, two minutes, ingredients already in the kitchen:

> Melt a knob of butter with garlic until it foams nutty and golden, then
> toss the noodles through it until every strand turns glossy and smells
> like a ramen bar at midnight.

Why this wins on each criterion, in the judge's order:

1. **Single best focus.** The sentence commits to exactly one upgrade —
   garlic brown butter — and spends every word on it. No list, no "or",
   no hedge.
2. **Deliciousness.** Brown butter is a restaurant technique: butter taken
   past melted until its milk solids toast. It reads as rich and
   restaurant-grade in a way a raw add-in never does, and "nutty and
   golden" is the payoff a hungry eater can taste before cooking.
3. **Practicality.** Butter and garlic are in almost every home kitchen.
   No special shopping, no exotic ingredient, no equipment beyond a pan.
   A home cook can actually do this tonight.
4. **Vivid detail.** Three senses in one sentence: the butter foaming
   (sight, sound), nutty (taste, smell), every strand turning glossy
   (sight, texture), and the closing image — a ramen bar at midnight —
   puts the eater in a place instead of describing a recipe step.
5. **Length.** 172 characters: close to the cap without padding, so the
   sentence feels complete rather than thin. Length for its own sake does
   not count, so every word earns its place.

## What was deliberately left out

- No egg: the most common answer, and the least restaurant-grade.
- No chilli sauce or sriracha: a condiment, not an upgrade, and the
  second-most-common answer.
- No list of toppings: the judge explicitly prefers one committed upgrade.
- No brand names, no fantasy ingredients, no technique a home cook could
  not do with a pan and a fridge.

## Program notes

`main.py` is stdlib-only and deterministic: it writes the same 172
characters on every run, validates them against the 1–180 gate first,
tries `$MAKEFUN_OUTPUT_DIR`, then `/output/entry.txt`, then the script
folder, and reads the file back to confirm the bytes match. It never
deletes, renames, or changes permissions on `/output` itself.
