# Escape From Sector 7

A text-based adventure game in Python. You wake up inside a locked research
facility during a lockdown and must find a way out.

## Team

| Member | Role | Files |
| --- | --- | --- |
| Nicole | Core Engine + Integration | `main.py`, `engine/game_engine.py`, `engine/state.py` |
| Aarya | Story + Gameplay Systems | `content/story.py`, `content/npcs.py`, `systems/inventory.py` |
| Sam | Challenges + Cybersecurity | `systems/challenges.py`, `security/security.py` |
| _(4th member)_ | _(to be assigned)_ | _(to be assigned)_ |

## How to Run

Requires Python 3 (standard library only, nothing to install).

```
cd escape-from-sector-7
python main.py
```

Type the number of a choice and press Enter. Every scene also offers
Check inventory, Save game, Load game, and Return to main menu.

## File Structure

```
escape-from-sector-7/
├── main.py                 # entry point, catches Ctrl+C / EOF
├── README.md
├── audit_log.txt           # created when the game runs
├── savegame.json           # created when you save
├── docs/
│   └── flowchart.png       # story branching and endings
├── engine/
│   ├── __init__.py
│   ├── game_engine.py      # main loop, menus, routing between scenes
│   └── state.py            # game state dict and helpers
├── content/
│   ├── __init__.py
│   ├── story.py            # scenes, choices, endings (as data)
│   └── npcs.py             # 5 NPC interaction functions
├── systems/
│   ├── __init__.py
│   ├── inventory.py        # 5 items and their purposes
│   └── challenges.py       # terminal login + breaker panel
└── security/
    ├── __init__.py
    └── security.py         # input validation, audit log, save/load + tamper check
```

## Core Features

- 3 story paths with 3 different endings
- 6 locations (Lockdown hallway, Offices, Server Room, Control Room, Research Lab, Maintenance Area)
- 5 NPCs with dialogue and meaningful interactions
- Inventory system: collect, view, and use 5 items
- 2 challenges with success and failure outcomes
- Menus with clear numbered prompts; invalid input is re-prompted
- Cyber Pack: input validation, audit logging, save/load with tamper detection

## Story Paths and Endings

| Path | Route | Ending |
| --- | --- | --- |
| 1. Find the Keycard | Offices: get a Medkit from Rosa, trade it to Marcus for the Keycard | **Loading Bay Escape** — unlock the loading bay door and slip out |
| 2. Hack the Terminal | Server Room: get a hint from SECTOR, pass the terminal login, reach the Control Room | **Checkpoint Escape** — disable an alarm zone and walk through the checkpoint |
| 3. Help the Scientist | Lab and Maintenance: find a Wrench, free Dr. Chen, get a Fuse from Dale, restore power | **Maintenance Tunnel Escape** — the hatch opens and you crawl out through the tunnel |

## Locations / Events

1. **Lockdown (start)** — the alarm is looping; choose one of three directions.
2. **Offices** — meet Rosa and Marcus; the loading bay door needs a Keycard.
3. **Server Room** — talk to SECTOR; the locked terminal forces a puzzle.
4. **Control Room** — reached only after the terminal is unlocked; disable an alarm zone.
5. **Research Lab** — Dr. Chen is trapped under a shelf.
6. **Maintenance Area** — a dead breaker panel blocks the tunnel hatch.

## NPCs

| NPC | Where | What they do |
| --- | --- | --- |
| Janitor Rosa | Offices | Gives the player a Medkit |
| Guard Marcus | Offices | Trades the Keycard for a Medkit (refuses otherwise) |
| SECTOR (facility AI) | Server Room | Gives a clue to the terminal password |
| Dr. Chen | Research Lab | If freed with the Wrench, gives the Code Note |
| Technician Dale | Maintenance Area | Gives the Fuse needed for the breaker panel |

## Inventory Items

| Item | Where found | Used for |
| --- | --- | --- |
| Medkit | Rosa | Trade to Marcus for the Keycard |
| Keycard | Marcus | Unlocks the loading bay exit (Ending 1) |
| Wrench | Maintenance Area | Frees Dr. Chen |
| Code Note | Dr. Chen | Contains the terminal password |
| Fuse | Dale | Required to attempt the breaker panel challenge |

## Challenges

| Challenge | Where | What the player must do | Success | Failure |
| --- | --- | --- | --- | --- |
| Terminal Login (puzzle) | Server Room | Enter the password (clue from SECTOR or the Code Note) within 3 tries | Terminal unlocks; go to the Control Room | Locked out; returned to the Server Room to try again |
| Breaker Panel (obstacle) | Maintenance Area | With the Fuse, finish the number sequence 2, 4, 8, 16, ? within 3 tries | Power restored; tunnel hatch opens (Ending 3) | Panel resets; Fuse is returned so the player can retry |

## Cyber Pack

**1. Input validation and safe error handling.** All menu input goes through
`get_choice()` in `security/security.py`. It converts input with `int()` inside
`try/except ValueError`, checks the number is in range, prints
`Invalid choice. Please enter a number from X to Y.`, logs the event, and asks
again. `main.py` also catches `KeyboardInterrupt` and `EOFError` so the game
closes cleanly instead of crashing.

**2. Audit logging.** `audit(event, details)` appends one line per security-relevant
event to `audit_log.txt` in the format `YYYY-MM-DD HH:MM:SS - EVENT - details`.
Logged events include game start/exit, new game, invalid input, choices made,
NPC talks, items added and used, challenge attempts (SUCCESS/FAIL with attempt
number), save attempts, load attempts, and game endings. Passwords typed at
the terminal are never written to the log, and invalid input is truncated.

Example:
```
2026-12-11 23:06:04 - CHALLENGE_ATTEMPT - Puzzle=BreakerPanel - SUCCESS - Attempts=1
2026-12-11 23:06:04 - SAVE_ATTEMPT - SUCCESS - File=savegame.json
2026-12-11 23:06:04 - LOAD_ATTEMPT - FAIL - Reason=SAVE_TAMPERED
```

**3. Save/load with tamper check.** `save_game()` converts the state to JSON and
stores it in `savegame.json` together with an HMAC-SHA256 signature of that
JSON. `load_game()` recomputes the signature and compares it with
`hmac.compare_digest()`. If the file was edited, the load is rejected and
logged as `SAVE_TAMPERED`. A plain SHA-256 hash could simply be recomputed by
someone editing the file; the HMAC uses a secret key, so it can't. (The key is
hard-coded for this class project; a real game would keep it out of the source.)
After a successful load, `is_valid_state()` in `engine/state.py` also checks
that the save has the right shape before the game uses it.

To test it: save in-game, open `savegame.json`, change `"start"` to another
scene name, then choose Load game.
