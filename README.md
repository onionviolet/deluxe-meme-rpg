# deluxe-meme-rpg

A text-mode meme dungeon crawler in one Python file. **Very early and very janky: it's one big script from a class project, and you can't really "level up" to a win yet.**

## Huh?

I made this for AP Computer Science Principles, with Google's Gemini helping me debug, simplify and understand the code (it says so in the file header, and I directed the design). You pick a name, a class and a difficulty, then wander a dungeon full of internet-flavored enemies, junk loot and bad decisions. It's for anyone who wants to kill a few minutes in a terminal.

## The fun parts

- About 30 enemies with a meme or office joke each: Sentient Mailbox, Karen (Manager Hunter), Philoso-raptor, Printer (Out of Cyan), Florida Man, and a Final Tax Form boss.
- Five classes (Brawler, Tank, Sneaker, Wizard?, Gamer) and a "Realistic" difficulty with tougher enemies and a weaker you.
- Dozens of random events: a mysterious button that might end the game, riddle quizzes, shady and honest merchants, a bard who follows you around, cake that may be a lie, a Plumbus.
- A Pokeball you can throw at enemies, plus a Gear screen to swap weapons and armor.
- Collect all six Infinity Stones and an empty Gauntlet, and you can snap your fingers to end the game.
- A watch-only "TRUE Auto Adventure" mode that plays itself with commentary, and sometimes just wanders off to become a cheese farmer.

## How?

Everything lives in `Deluxe meme rpg.py`: a global `player` dict, tables for enemies and loot, and a menu loop that rolls weighted random events each time you explore. No dependencies beyond the standard library.

## Run it

1. Clone it and `cd` in.
2. Run it (the filename has spaces, so keep the quotes):

```
python3 "Deluxe meme rpg.py"
```

I checked that it starts, takes input and plays a fight on Python 3.15. It should run on any recent Python 3.

## Jank

- `WIN_LEVEL` is set to `1`, which looks like a leftover test value. Level 1 already counts as "won", so XP never turns into levels, and the only real way to win is the Infinity Gauntlet snap.
- `auto_explore_step` is defined twice, so the second copy quietly replaces the first.
- It's one 2,400-line file with global state and a lot of copy-pasted event code. It works, but I wouldn't call it clean.

## License

None, all rights reserved.
