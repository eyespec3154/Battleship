# Battleship

A two-player naval strategy game played in one terminal. 


You need Python 3.10 or newer.
```powershell
py main.py
```
On macOS or Linux, run `python3 main.py`.


1. Each player chooses manual or random placement. The fleet contains a Dreadnought (4 squares), Frigate (3), Cutter (2), and Scout (2).
2. For manual placement, enter a starting coordinate and direction, such as `2,3 H`. Coordinates are column, row, from 1 to 10. `H` extends right and `V` extends down.
3. On your turn, enter a target such as `4,7`. The shot board marks untried squares with `~`, misses with `o`, and hits with `X`. Pass the terminal when prompted.
4. Sink all four opposing ships to win. The game announces the winner and turn count and offers a rematch.

## Power-ups

Each player starts with one randomly chosen power-up. Enter `P` to use it in place of a normal shot. Press Enter at the power-up prompt to cancel and return to the shot prompt.

- **Sonar** counts unhit ship squares in a 3×3 area around a coordinate. At the edge, it scans only squares on the board.
- **Double Shot** fires at two different untried squares. Enter both targets with a slash between them, such as `2,3 / 4,5`.
- **Line Shot** fires at three consecutive untried squares. Enter a starting coordinate and `H` or `V`, such as `2,3 H`.
