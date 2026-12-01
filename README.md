# Advent 2026

My December 2026 run through advent-style challenges: coding, security, DevOps, AI, puzzles and math. Each event has its own folder with notes and solutions.

**Live progress page:** https://jonathangun.github.io/advent-2026/

All times are Jakarta time (WIB, UTC+7).

## Progress

<!-- progress:start -->
**1/461** days done · **0/26** events finished

| Event | Category | Dates (WIB) | Release (WIB) | Progress | Status |
|---|---|---|---|---|---|
| [Advent of Code](https://adventofcode.com/) * | Coding | Dec 1 – Dec 12 | 12:00 | [0/12](advent-of-code/) | ☐ |
| [AI Advent Challenge](https://aiadventchallenge.com/) | AI & ML | Dec 1 – Dec 25 | not stated | [0/25](ai-advent-challenge/) | ☐ |
| [Advent of Pwn](https://pwn.college/advent-of-pwn) * | Security / CTF | Dec 1 – Dec 12 | 07:00 | [0/12](advent-of-pwn/) | ☐ |
| [TryHackMe Advent of Cyber](https://tryhackme.com/adventofcyber26) | Security / CTF | Dec 1 – Dec 24 | 23:00 | [0/24](tryhackme-advent-of-cyber/) | ☐ |
| [Kaggle Santa 2026](https://www.kaggle.com/competitions/santa-2026) * | AI & ML | Open now – end not confirmed | — | [0/1](kaggle-santa-2026/) | ☐ |
| [Advent of Rust](https://www.rustfinity.com/advent-of-rust) | Coding | Dec 1 – Dec 25 | 12:00 | [0/25](advent-of-rust/) | ☐ |
| [SANS Holiday Hack Challenge](https://www.sans.org/cyber-ranges/holiday-hack-challenge) | Security / CTF | Open now – Jan 6, 2027 | — | [0/1](sans-holiday-hack/) | ☐ |
| [Everybody Codes: GridOS Tournament 2](https://everybody.codes/gridos/2/quests) | Coding | Dec 14, Dec 16, Dec 18, Dec 20, Dec 22 | 06:00 | [0/5](everybody-codes-gridos-2/) | ☐ |
| [Advent of DevOps](https://devops-daily.com/advent-of-devops) | DevOps & DB | Dec 1 – Dec 25 | not stated | [0/25](advent-of-devops/) | ☐ |
| [Advent of Postgres](https://devops-daily.com/advent-of-postgres) | DevOps & DB | Dec 1 – Dec 24 | 07:00 | [0/24](advent-of-postgres/) | ☐ |
| [ML Security Advent Calendar](https://adventcalendar.mlsecurityhub.com/) | Security / CTF | Dec 1 – Dec 24 | not stated | [0/24](ml-security-advent/) | ☐ |
| [Flagvent](https://flagvent.org/) * | Security / CTF | Dec 2 – Dec 26 | 03:00 | [0/25](flagvent/) | ☐ |
| [Advent of Chess](https://www.adventofchess.com/) | Math & chess | Dec 1 – Dec 24 | 06:00 | [0/24](advent-of-chess/) | ☐ |
| [MATH+ Mathekalender](https://www.mathekalender.de/wp/) | Math & chess | Dec 1 – Dec 24 | 22:00 | [0/24](mathekalender/) | ☐ |
| [C# Advent](https://csadvent.christmas/) | Reading | Dec 1 – Dec 25 | 12:00 | [0/25](csharp-advent/) | ☐ |
| [F# Advent Calendar](https://sergeytihon.com/fsadvent/) | Reading | Dec 1 – Dec 24 | not stated | [0/24](fsharp-advent/) | ☐ |
| [GridPuzzles Advent](https://gridpuzzles.app/advent/) | Puzzles | Dec 1 – Dec 24 | 00:00 | [1/24](gridpuzzles-advent/) | 🟨 |
| [Puzzle Square JP Advent](https://puzsq.logicpuzzle.app/campaign/advent-calendar/2026) * | Puzzles | Dec 1 – Dec 25 | not stated | [0/25](puzzle-square-jp-advent/) | ☐ |
| [Tryhard Puzzles Advent](https://tryhardpuzzles.com/advent-calendar) | Puzzles | Dec 1 – Dec 24 | 13:00 | [0/24](tryhard-puzzles-advent/) | ☐ |
| [Holiday Hoopla (Vitamin C Squad)](https://vitamincsquad.com/) | Puzzles | Dec 26 – Dec 31 | — | [0/1](holiday-hoopla/) | ☐ |
| [NYE 2026: Alphabet Soup](https://puzzlehunt.azurewebsites.net/nye26/play) | Puzzles | Jan 1, 2027 – Jan 8, 2027 | 03:31 | [0/1](nye-2026-alphabet-soup/) | ☐ |
| [PUZZDLE Advent-ure](https://puzzdle.net/hunts/advent-ure) | Puzzles | Dec 1 – Dec 25 | 19:00 | [0/25](puzzdle-advent-ure/) | ☐ |
| [ECPH3: Escape Characters](https://ecph.site/) | Puzzles | Dec 5 – Dec 21 | 01:00 | [0/1](ecph-escape-characters/) | ☐ |
| [MathMap: Waiting for Christmas](https://mathmap.xyz/courses/advent/) | Math & chess | Dec 1 – Dec 24 | not stated | [0/24](mathmap-waiting-for-christmas/) | ☐ |
| [MathMap: Waiting for New Year](https://mathmap.xyz/courses/advent/) | Math & chess | Dec 8 – Dec 31 | not stated | [0/24](mathmap-waiting-for-new-year/) | ☐ |
| [SadServers Advent](https://sadservers.com/advent) | DevOps & DB | Dec 1 – Dec 12 | not stated | [0/12](sadservers-advent/) | ☐ |

\* Dates or day count assumed from last year's pattern.
<!-- progress:end -->

## How progress is tracked

Progress lives in one place, [`events.json`](events.json). Each event has a `done` list of finished day numbers (for a hunt or a long competition, `[1]` means finished). Edit that list and push: the progress page reads `events.json` directly, and a GitHub Action rebuilds the table above. To rebuild it locally, run `python3 scripts/build_readme.py`.

## What's shared here

- **Advent of Code:** puzzle text and inputs are not included, because its creator asks people not to share them. Only my solution code goes here.
- **CTFs and security events:** write-ups are published only after each event allows sharing solutions. Most ban it while the event is live.
- **Inputs:** input files (`input.txt`, `inputs/`) are ignored by git.
