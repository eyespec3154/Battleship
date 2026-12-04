import random
from dataclasses import dataclass, field

BOARD_SIZE = 10
WATER = "~"
HIT = "X"
MISS = "o"

# Keep the longest ship first so it is easy to find room during fleet setup.
FLEET = {
    "Dreadnought": 4,
    "Frigate": 3,
    "Cutter": 2,
    "Scout": 2,
}
DIRECTIONS = {"H": (1, 0), "V": (0, 1)}
POWER_UPS = {
    "Sonar": "Scan a 3×3 area for unhit ship squares.",
    "Double Shot": "Fire at two different squares you have yet to try.",
    "Line Shot": "Fire at three untried squares in a row or column.",
}


def create_board():
    # Keys are (column, row) pairs. A square can be looked up directly by coordinate.
    return {
        (column, row): WATER
        for row in range(1, BOARD_SIZE + 1)
        for column in range(1, BOARD_SIZE + 1)
    }


@dataclass
class Player:
    name: str
    # The factory gives each player separate boards, including after a rematch.
    ships: dict = field(default_factory=create_board)
    shots: dict = field(default_factory=create_board)
    power_up: str | None = None


def parse_coordinate(text):
    """Convert terminal input like '2, 3' into a board coordinate."""
    parts = text.split(",")
    if len(parts) != 2:
        raise ValueError("Enter a coordinate as x,y, for example 2,3.")
    try:
        column, row = (int(part) for part in parts)
    except ValueError:
        raise ValueError("Enter two whole numbers separated by a comma.") from None
    if not (1 <= column <= BOARD_SIZE and 1 <= row <= BOARD_SIZE):
        raise ValueError(f"Both numbers must be between 1 and {BOARD_SIZE}.")
    return column, row


def line_squares(start, direction, length):
    """List the squares extending right (H) or down (V) from the start."""
    column, row = start
    step_column, step_row = DIRECTIONS[direction]
    return [
        (column + offset * step_column, row + offset * step_row)
        for offset in range(length)
    ]


def place_ship(board, ship, start, direction):
    # Check the whole ship first so a rejected placement leaves the board intact.
    squares = line_squares(start, direction, FLEET[ship])
    if any(square not in board for square in squares):
        raise ValueError("That ship would extend off the board.")
    if any(board[square] != WATER for square in squares):
        raise ValueError("That ship would overlap another ship.")
    for square in squares:
        board[square] = ship


def place_random_fleet(board):
    for ship, length in FLEET.items():
        # Build a list of legal placements before randomly selecting one.
        placements = []
        for start in board:
            for direction in DIRECTIONS:
                squares = line_squares(start, direction, length)
                if all(board.get(square) == WATER for square in squares):
                    placements.append((start, direction))
        start, direction = random.choice(placements)
        place_ship(board, ship, start, direction)


def fire_shots(attacker, defender, squares):
    # Validate the full volley before recording any shots.
    if len(set(squares)) != len(squares):
        raise ValueError("Choose different squares for each shot.")
    if any(square not in attacker.shots for square in squares):
        raise ValueError("All shots must be on the board.")
    if any(attacker.shots[square] != WATER for square in squares):
        raise ValueError("You already fired at one of those squares.")
    return [
        (square, _resolve_shot(attacker, defender, square)) for square in squares
    ]


def _resolve_shot(attacker, defender, square):
    ship = defender.ships[square]
    if ship == WATER:
        attacker.shots[square] = MISS
        return "Miss!"

    attacker.shots[square] = HIT
    # A ship sinks when every square with its name has been hit.
    if all(
        attacker.shots[position] == HIT
        for position, occupant in defender.ships.items()
        if occupant == ship
    ):
        return f"Hit! You sank the {ship}."
    return "Hit!"


def sonar_count(attacker, defender, center):
    column, row = center
    # Board lookup skips off-board squares when the scan touches an edge.
    nearby = [
        (scan_column, scan_row)
        for scan_row in range(row - 1, row + 2)
        for scan_column in range(column - 1, column + 2)
    ]
    return sum(
        defender.ships.get(square, WATER) != WATER and attacker.shots[square] == WATER
        for square in nearby
    )


def fleet_sunk(attacker, defender):
    # Ignore water and check whether every ship square is marked as a hit.
    return all(
        attacker.shots[square] == HIT
        for square, occupant in defender.ships.items()
        if occupant != WATER
    )


def format_board(board):
    # Ship names become initials. Water, hit, and miss are already single characters.
    rows = ["   " + " ".join(f"{column:>2}" for column in range(1, BOARD_SIZE + 1))]
    for row in range(1, BOARD_SIZE + 1):
        cells = " ".join(
            f"{board[(column, row)][0]:>2}" for column in range(1, BOARD_SIZE + 1)
        )
        rows.append(f"{row:>2} {cells}")
    return "\n".join(rows)
