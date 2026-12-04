import random
import sys

import gamelogic


def clear_screen():
    # Move the cursor to the top of a terminal and clear the visible screen.
    if sys.stdout.isatty():
        print("\033[2J\033[H", end="", flush=True)


def handoff(player, previous_player=None):
    # Let the outgoing player read their results before passing the terminal.
    if previous_player is player:
        input(f"\n{player.name}, press Enter to continue to your first turn. ")
        clear_screen()
        return
    if previous_player is not None:
        input(f"\n{previous_player.name}, press Enter when ready to pass the terminal. ")
    clear_screen()
    input(f"{player.name}, press Enter when you're ready. ")


def ask_choice(prompt, choices):
    while True:
        answer = input(prompt).strip().upper()
        if answer in choices:
            return answer
        print(f"Enter one of these choices: {', '.join(choices)}.")


def parse_placement(text):
    # Split off the direction separately so coordinates with spaces still work.
    parts = text.rsplit(maxsplit=1)
    if len(parts) != 2 or parts[1].upper() not in gamelogic.DIRECTIONS:
        raise ValueError("Enter a coordinate followed by H or V, for example 2,3 H.")
    return gamelogic.parse_coordinate(parts[0]), parts[1].upper()


def set_up_fleet(player):
    mode = ask_choice("Place ships manually (M) or randomly (R)? ", ("M", "R"))
    if mode == "R":
        gamelogic.place_random_fleet(player.ships)
    else:
        print("H extends right from the starting square. V extends down.")
        for ship, length in gamelogic.FLEET.items():
            print(gamelogic.format_board(player.ships))
            while True:
                try:
                    start, direction = parse_placement(
                        input(f"Place the {ship} ({length} squares) as x,y H or x,y V: ")
                    )
                    gamelogic.place_ship(player.ships, ship, start, direction)
                except ValueError as error:
                    print(error)
                else:
                    break

    print(f"\n{player.name}'s fleet")
    print(gamelogic.format_board(player.ships))
    player.power_up = random.choice(tuple(gamelogic.POWER_UPS))
    print(f"Power-up: {player.power_up}. {gamelogic.POWER_UPS[player.power_up]}")


def show_shots(player, opponent, squares):
    for (column, row), result in gamelogic.fire_shots(player, opponent, squares):
        print(f"({column},{row}) {result}")


def use_power_up(player, opponent):
    power = player.power_up
    if power == "Sonar":
        text = input("Enter the scan center as x,y, or press Enter to cancel: ").strip()
        if not text:
            return False
        center = gamelogic.parse_coordinate(text)
        count = gamelogic.sonar_count(player, opponent, center)
        print(f"Sonar found {count} unhit ship squares in the scan area.")
    elif power == "Double Shot":
        text = input("Enter two targets like 2,3 / 4,5, or press Enter to cancel: ").strip()
        if not text:
            return False
        targets = text.split("/")
        if len(targets) != 2:
            raise ValueError("Enter two coordinates separated by a slash.")
        squares = [gamelogic.parse_coordinate(target) for target in targets]
        show_shots(player, opponent, squares)
    elif power == "Line Shot":
        text = input("Enter a start and direction like 2,3 H, or press Enter to cancel: ").strip()
        if not text:
            return False
        start, direction = parse_placement(text)
        show_shots(player, opponent, gamelogic.line_squares(start, direction, 3))
    else:
        raise ValueError("You have already used your power-up.")

    # Cancelled or invalid actions exit before consuming the power-up.
    player.power_up = None
    return True


def take_turn(player, opponent, turn):
    print(f"\nTurn {turn} | {player.name}'s shots")
    print(gamelogic.format_board(player.shots))
    print("~ untried   o miss   X hit")
    prompt = "Enter a shot as x,y: "
    if player.power_up:
        print(f"Power-up available: {player.power_up}. {gamelogic.POWER_UPS[player.power_up]}")
        prompt = "Enter a shot as x,y or P to use your power-up: "

    # A successful shot or power-up ends the turn. Invalid inputs let the player retry.
    while True:
        action = input(prompt).strip()
        try:
            if action.upper() == "P":
                if use_power_up(player, opponent):
                    return
            else:
                square = gamelogic.parse_coordinate(action)
                show_shots(player, opponent, [square])
                return
        except ValueError as error:
            print(error)


def play_match():
    player_one = gamelogic.Player("Player 1")
    player_two = gamelogic.Player("Player 2")
    handoff(player_one)
    set_up_fleet(player_one)
    handoff(player_two, player_one)
    set_up_fleet(player_two)

    # Pick who starts after both fleets are ready.
    player, opponent = random.sample((player_one, player_two), 2)
    previous_player = player_two
    turn = 1
    while True:
        handoff(player, previous_player)
        take_turn(player, opponent, turn)
        if gamelogic.fleet_sunk(player, opponent):
            print(f"\n{player.name} wins after {turn} turns!")
            return
        previous_player = player
        player, opponent = opponent, player
        turn += 1


def main():
    while True:
        clear_screen()
        print("Battleship | Two players, one terminal")
        print("Place your fleets, then take turns firing until one fleet sinks.")
        print("Enter coordinates as x,y (column, row). Each player gets one single-use power-up.\n")
        play_match()
        if ask_choice("Play again? (Y/N) ", ("Y", "N")) == "N":
            print("Thanks for playing!")
            return


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGame ended.")
