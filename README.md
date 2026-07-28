# 🧪🔑 Potions and Keys: Part 2

> **Status:** Pre-Release 1 — early build, expect bugs, missing content, and rough edges!

A text-based RPG built in Python. Brew potions, find keys, and uncover the mysteries waiting for you in this sequel to *Potions and Keys*.

---

## 📖 About

Potions and Keys: Part 2 continues the story from the original game with new puzzles, new areas to explore, and new secrets to unlock — all through classic text-based gameplay.

> ✏️ *You are a Person Who was stranded in the woods, but you saw a mansion in the distance, so you decide to go inside the mansion, but little did you know, it was infested with monsters.*

---

## ✨ Features

- 🗺️ Explore a fully connected map of rooms (Hall, Kitchen, Garage, Garden, Forest, Grand Doors, and more)
- 🎒 Simple `go <direction>` / `get <item>` command system
- ⚔️ Five tiers of weapons — Common, Uncommon, Epic, Mythical, and Legendary — earned in the Weapon Room
- 👹 Room-specific monster encounters with weapon-tier-based win chances
- 🧪🔑 Potion and key drop system after defeating enemies
- 🚪 A final confrontation with the Owner at the Grand Doors — reach it with a Legendary weapon for a shot at winning

---

## 🚀 Getting Started

### Requirements

- Python 3.x (uses only the standard library — no extra packages needed)

### Installation

```bash
git clone https://github.com/yourusername/potions-and-keys-part-2.git
cd potions-and-keys-part-2
```

> ⚠️ This script imports a companion module, `Potionsandkeyspart2loop.py`, which must be in the same folder — it provides the `map()` and `Stats()` functions shown below.

### Running the Game

```bash
python <your_main_script>.py
```

### Map

```
         N
         ^          +-------------+      +-------------+
         |          | Weapon Room |----->|   Garage    |
     W <-+-> E      |   (Vault)   |      | (Matchbox)  |
         |          +-------------+      +-------------+
         v                                        ^
         S                                        |
                                                  |
                    +-------------+      +-------------+
                    |  Bathroom   |<-----| Living Room |
                    | (Poop Mon.) |      | (Cleaner)   |
                    +-------------+      +-------------+
                                                  ^
                                                  |
                                                  |
                    +-------------+      +-------------+----->+-------------+
                    |    Hall     |----->| Dining Room |----->| Grand Doors |
                    |    (Key)    |      |  (Potion)   |      |   (Owner)   |
                    +------+------+      +------+------+      +-------------+
                           |                    |
                           |                    |
                           v                    v
                    +-------------+      +-------------+
                    |   Kitchen   |      |   Garden    |
                    |  (Monster)  |      |(Ice Tickler)|
                    +-------------+      +------+------+
                                                 |
                                                 |
                                                 v
                                         +-------------+----->+-------------+
                                         |   Forest    |----->|  Campsite   |
                                         |   (Wood)    |      |(Ice Tickler)|
                                         +-------------+      +-------------+   
```

### How to Play

Type commands at the `>>>` prompt:

- `go <direction>` — move between rooms (e.g. `go east`)
- `get <item>` — pick up the item in your current room (e.g. `get key`)

Collect a key and a potion, then head to the Weapon Room to roll for a weapon. Use your weapon to take on the monsters blocking your path — better weapons mean better odds. Make your way to the Grand Doors and face the Owner to win.

---

## ⚠️ Pre-Release Notes

This is **Pre-Release 1** — an early look at the game. Things to expect:

- Incomplete content / placeholder text
- Possible bugs or crashes
- Features still in progress

Feedback and bug reports are welcome!

---

## 📄 License

> ✏️ *MIT Lisence*

---

## 🙏 Credits

Created by progamerutube4132-web.

Part of the *Potions and Keys* series.
