# LAB-4: Dig Dug Repair Lab

**Course:** Software Engineering (SE)  
**Starter Repository:** `SETAPESU26/29_digDug`  
**Student:** Nidhi L (`PES1UG24CS298`)

---

## Completed Tasks

### Task 1: Fix the enemy pathfinding bug (`bfs_path`)
- **Bug:** `bfs_path()` used `cell = queue.pop()`, removing from the right end of `collections.deque` (LIFO / depth-first behavior), causing enemies to take long winding routes through cleared tunnels.
- **Fix:** Changed to `cell = queue.popleft()` (FIFO breadth-first search) so enemies always take the shortest cleared path toward the player.

### Task 2: Implement `dirt_color(row)`
- Added 4 distinct geological strata RGB bands based on depth:
  - Rows `1–3` (Topsoil): `(186, 128, 72)`
  - Rows `4–6` (Clay layer): `(156, 92, 54)`
  - Rows `7–9` (Deep subsoil): `(122, 66, 48)`
  - Rows `10–13` (Bedrock): `(84, 48, 44)`

### Task 3: Implement `on_enemy_popped(enemy, score)`
- Spawns an 18-particle radial burst (`PARTICLES`) at the popped enemy's cell coordinates, animated and faded out across frames in `Game.update()` and `Game.draw()`.

### Task 4: Implement `enemy_speed_multiplier(level)`
- Returns `1 + 0.1 * level` so enemies progressively speed up on each higher level.

---

## Folder Structure

```
LAB-4/
├── README.md
├── game.py
├── before.mp4
├── after.mp4
└── chat_history.pdf
```

---

## How to Run

```bash
pip install pygame
python game.py
```

**Controls:** Arrow keys to dig/move, `Space` to pump, `R` to reset.
