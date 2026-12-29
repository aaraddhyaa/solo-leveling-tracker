# Devlog

## Day 1 - 27 Dec 2026
- Installed Git and verified Git, Python, and VS Code
- Created the solo-leveling-tracker project folder
- Wrote main.py, README.md, and .gitignore
- Ran py main.py: SYSTEM ONLINE
- Made first Git commit and pushed to GitHub
- Learned: Git tracks snapshots of my project on my laptop; GitHub stores the repository online. user.name and user.email are setting labels, not placeholders to replace.

## Day 2 - 28 Dec 2026
- Replaced the fixed print statements in main.py with Quest and Player classes
- Player now holds name, rank, level, XP, 7 stats, and a quest list
- Added 4 daily quests and printed a full status window with all quests OPEN
- Learned: A class is a template or form. __init__ fills the form when a new object is created, and self means this particular quest or player.



## Day 3 - 29 December 2026

- Added `complete_quest` to the `Player` class, designed logic-first before coding.
- Completing a quest adds its XP reward and increases the related stat by XP / 5.
- Guard check first: an already completed quest gives no XP again.
- XP is a lifetime total. Level 2 at 100 XP, Level 3 at 300, Level 4 at 600; each level costs more than the last.
- Added a weekly boss quest (50 XP, Career). Completing all quests: Level 2, 120 XP.
- Future design: level up only after earning 50-60 XP daily for two weeks, once the program can save daily history.
