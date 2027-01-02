import random
import puzzle
from solvers.backtracking import solve_backtracking
from solvers.branch_bound import solve_branch_and_bound


def display_board(board):
    print("+----+----+----+----+")

    for i in range(0, 16, 4):
        row = board[i:i + 4]

        for tile in row:
            if tile == 0:
                print("|    ", end="")
            else:
                print(f"| {tile:2} ", end="")

        print("|")
        print("+----+----+----+----+")



def get_user_board():
    while True:
        print("Enter 16 numbers separated by spaces.")
        print("Use 0 to represent the empty tile.")

        user_input = input("Enter puzzle: ")

        try:
            board = tuple(map(int, user_input.split()))
        except ValueError:
            print("Invalid input! Enter numbers only.")
            continue

        if not puzzle.validate_board(board):
            print("Invalid board! Enter numbers 0 to 15 exactly once.")
            continue

        if not puzzle.is_solvable(board):
            print("This puzzle is unsolvable. Try another puzzle.")
            continue

        return board

def generate_puzzle(shuffle_moves=5):
    board = puzzle.goal_state()

    for i in range(shuffle_moves):
        neighbors = puzzle.get_neighbors(board)
        board, moved_tile = random.choice(neighbors)

    return board


def select_algorithm():
    while True:
        print("\nSelect Algorithm:")
        print("1. Backtracking")
        print("2. Branch and Bound")

        choice = input("Enter algorithm choice: ")

        if choice == "1":
            return "backtracking"

        elif choice == "2":
            return "branch_bound"

        else:
            print("Invalid algorithm choice! Try again.")


def run_solver(board, algorithm):
    print("\nSolving puzzle...")

    if algorithm == "backtracking":
        result = solve_backtracking(
            board,
            max_depth=5,
            max_nodes=100000
        )

    elif algorithm == "branch_bound":
        result = solve_branch_and_bound(
            board,
            max_nodes=500000
        )

    else:
        raise ValueError("Unknown algorithm")

    return result


def display_solution(result):
    if not result["solved"]:
        print("\nSolution not found!")
        print("Reason:", result["message"])
        return

    path = result["path"]
    moves = result["moves"]

    print("\nSolution found!")
    print("Total moves:", result["solution_cost"])

    for step, board in enumerate(path):
        print(f"\nStep {step}:")

        if step == 0:
            print("Initial board")
        else:
            print("Moved tile:", moves[step - 1])

        display_board(board)

    print("\nGoal state reached!")


def display_performance(result):
    print("\n" + "=" * 40)
    print("       PERFORMANCE METRICS")
    print("=" * 40)

    print("Solved:", result["solved"])
    print("Solution cost:", result["solution_cost"])
    print("Nodes generated:", result["nodes_generated"])
    print("Nodes expanded:", result["nodes_expanded"])
    print("Nodes pruned:", result["nodes_pruned"])
    print("Backtracks:", result["backtracks"])

    print(f"Execution time: {result['execution_time']:.6f} seconds")
    print(f"Execution time: {result['execution_time'] * 1000:.4f} ms")

    print("Optimality certified:", result["optimal"])
    print("Status:", result["message"])

    print("=" * 40)


if __name__ == "__main__":
    print("Fifteen Puzzle Solver")

    print("1. Enter puzzle manually")
    print("2. Generate random puzzle")

    choice = input("Enter your choice: ")

    if choice == "1":
        board = get_user_board()

    elif choice == "2":
        board = generate_puzzle(5)

    else:
        print("Invalid choice!")
        raise SystemExit

    print("\nInitial Puzzle:")
    display_board(board)

    print("Solvable:", puzzle.is_solvable(board))

    algorithm = select_algorithm()
    print("Selected algorithm:", algorithm)

    result = run_solver(board, algorithm)

    display_solution(result)

    display_performance(result)