import puzzle
from statistics import mean, median
from solvers.backtracking import solve_backtracking
from solvers.branch_bound import solve_branch_and_bound
TEST_PUZZLES = {
    "Already Solved": (
        1, 2, 3, 4,
        5, 6, 7, 8,
        9, 10, 11, 12,
        13, 14, 15, 0
    ),

    "Puzzle 1 - One Move": (
        1, 2, 3, 4,
        5, 6, 7, 8,
        9, 10, 11, 12,
        13, 14, 0, 15
    ),

    "Puzzle 2 - Two Moves": (
        1, 2, 3, 4,
        5, 6, 7, 8,
        9, 10, 11, 12,
        13, 0, 14, 15
    ),

    "Puzzle 3 - Three Moves": (
        1, 2, 3, 4,
        5, 6, 7, 8,
        9, 10, 11, 12,
        0, 13, 14, 15
    ),

    "Puzzle 4 - Four Moves": (
        1, 2, 3, 4,
        5, 6, 7, 8,
        0, 10, 11, 12,
        9, 13, 14, 15
    )
}
def compare_algorithms(board, reverse_order=False):
    def run_backtracking():
        return solve_backtracking(
            board,
            max_depth=5,
            max_nodes=100000
        )

    def run_branch_bound():
        return solve_branch_and_bound(
            board,
            max_nodes=100000
        )

    if reverse_order:
        branch_bound_result = run_branch_bound()
        backtracking_result = run_backtracking()

    else:
        backtracking_result = run_backtracking()
        branch_bound_result = run_branch_bound()

    return {
        "backtracking": backtracking_result,
        "branch_bound": branch_bound_result
    }
def run_benchmark(repetitions=10):
    benchmark_results = []

    for puzzle_name, board in TEST_PUZZLES.items():

        algorithm_runs = {
            "backtracking": [],
            "branch_bound": []
        }

        for run_index in range(repetitions):
            results = compare_algorithms(
                board,
                reverse_order=(run_index % 2 == 1)
            )

            for algorithm in algorithm_runs:
                algorithm_runs[algorithm].append(
                    results[algorithm]
                )

        for algorithm, runs in algorithm_runs.items():

            times = [
                result["execution_time"] * 1000
                for result in runs
            ]

            successful_runs = sum(
                result["solved"] for result in runs
            )
            generated_nodes = [
                result["nodes_generated"]
                for result in runs
            ]

            expanded_nodes = [
                result["nodes_expanded"]
                for result in runs
            ]

            solution_costs = [
                result["solution_cost"]
                for result in runs
                if result["solved"]
            ]

            optimal_runs = sum(
                result["solved"] and result["optimal"]
                for result in runs
            )

            benchmark_results.append({
                "puzzle": puzzle_name,
                "algorithm": algorithm,
                "repetitions": repetitions,
                "successful_runs": successful_runs,

                "average_time_ms": mean(times),
                "median_time_ms": median(times),
                "minimum_time_ms": min(times),
                "maximum_time_ms": max(times),

                "average_generated": mean(generated_nodes),
                "average_expanded": mean(expanded_nodes),

                "average_cost": (
                    mean(solution_costs)
                    if solution_costs else None
                ),

                "optimal_runs": optimal_runs
            })


    return benchmark_results
def display_benchmark(results):
    print("\nBENCHMARK CONDITIONS")
    print("-" * 60)

    print("Test puzzles:", len(TEST_PUZZLES))
    print("Repetitions per algorithm:", results[0]["repetitions"])
    print("Total executions:", sum(
        result["repetitions"] for result in results
    ))

    print("Maximum nodes per solver: 100000")
    print("Backtracking maximum depth: 5")
    print("Branch and Bound: No explicit depth limit supplied")
    print("Execution order: Alternating")
    print("Visualization callbacks: Not supplied")

    print("\nLIMITATIONS")
    print("Results apply only to the selected test puzzles.")
    print("Node counting definitions may differ between solvers.")
    print("Execution times may vary between runs.")
    print("Solver depth restrictions are not identical.")
    print("\n" + "=" * 120)
    print("MULTIPLE PUZZLE BENCHMARK RESULTS")
    print("=" * 120)

    print(
        f"{'Puzzle':<25}"
        f"{'Algorithm':<17}"
        f"{'Solved':>8}"
        f"{'Avg(ms)':>12}"
        f"{'Median(ms)':>12}"
        f"{'Min(ms)':>12}"
        f"{'Max(ms)':>12}"
    )

    print("-" * 120)

    for result in results:
        solved = (
            f"{result['successful_runs']}/"
            f"{result['repetitions']}"
        )

        print(
            f"{result['puzzle']:<25}"
            f"{result['algorithm']:<17}"
            f"{solved:>8}"
            f"{result['average_time_ms']:>12.4f}"
            f"{result['median_time_ms']:>12.4f}"
            f"{result['minimum_time_ms']:>12.4f}"
            f"{result['maximum_time_ms']:>12.4f}"
        )

    print("=" * 120)

    print("\nSEARCH EFFICIENCY AND SOLUTION QUALITY")
    print("=" * 120)

    print(
        f"{'Puzzle':<25}"
        f"{'Algorithm':<17}"
        f"{'Generated':>12}"
        f"{'Expanded':>12}"
        f"{'Avg Cost':>12}"
        f"{'Optimal':>12}"
    )

    print("-" * 120)

    for result in results:
        cost = result["average_cost"]

        cost_text = (
            f"{cost:.1f}" if cost is not None
            else "N/A"
        )

        optimal = (
            f"{result['optimal_runs']}/"
            f"{result['repetitions']}"
        )

        print(
            f"{result['puzzle']:<25}"
            f"{result['algorithm']:<17}"
            f"{result['average_generated']:>12.1f}"
            f"{result['average_expanded']:>12.1f}"
            f"{cost_text:>12}"
            f"{optimal:>12}"
        )

    print("=" * 120)
if __name__ == "__main__":
    results = run_benchmark(10)

    display_benchmark(results)
