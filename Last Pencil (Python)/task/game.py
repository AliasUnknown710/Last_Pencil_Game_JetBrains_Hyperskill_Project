# --- GET INITIAL NUMBER OF PENCILS ---
while True:
    num_str = input("How many pencils would you like to use:\n")

    if not num_str.isdigit():
        print("The number of pencils should be numeric")
        continue

    num = int(num_str)

    if num == 0:
        print("The number of pencils should be positive")
        continue

    num_of_pencils = num
    break


# --- GET FIRST PLAYER ---
players = ["John", "Jack"]

while True:
    first_player = input("Who will be the first (John, Jack):\n")
    if first_player not in players:
        print("Choose between 'John' and 'Jack'")
        continue
    break

current_player = first_player


# --- GAME LOOP ---
while num_of_pencils > 0:
    print("|" * num_of_pencils)
    print(f"{current_player}'s turn!")

    # BOT TURN (Jack)
    if current_player == "Jack":
        # winning move if possible
        if num_of_pencils % 4 == 0:
            taken = 3
        elif num_of_pencils % 4 == 3:
            taken = 2
        elif num_of_pencils % 4 == 2:
            taken = 1
        else:
            # losing position → any move is fine
            taken = 1

        print(taken)

    else:
        # USER TURN (John)
        while True:
            move_str = input()

            if not move_str.isdigit():
                print("Possible values: '1', '2' or '3'")
                continue

            taken = int(move_str)

            if taken not in [1, 2, 3]:
                print("Possible values: '1', '2' or '3'")
                continue

            if taken > num_of_pencils:
                print("Too many pencils were taken")
                continue

            break

    # apply move
    num_of_pencils -= taken

    # check for winner
    if num_of_pencils == 0:
        winner = "Jack" if current_player == "John" else "John"
        print(f"{winner} won!")
        break

    # switch players
    current_player = "Jack" if current_player == "John" else "John"