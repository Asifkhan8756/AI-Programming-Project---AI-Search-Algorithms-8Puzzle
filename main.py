"""
main.py
Run experiments comparing BFS vs A* for the 8-puzzle.
Creates simple plots (optional) and prints a clear summary.
"""

# Import both algorithms + helper utilities
from puzzle_solver import bfs, astar, print_board, board_to_state, is_solvable

# Test definition: fixed goal + multiple start boards

def get_test_boards():
    # Standard 8-puzzle goal configuration
    goal = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 0]
    ]

    # Some example start states
    tests = [
        {"name": "Test 1", "start": [[1, 2, 3], [4, 0, 5], [7, 8, 6]]},
        {"name": "Test 2", "start": [[1, 2, 3], [0, 4, 6], [7, 5, 8]]},
        {"name": "Test 3", "start": [[1, 3, 0], [4, 2, 5], [7, 8, 6]]},
        {"name": "Test 4", "start": [[0, 1, 3], [4, 2, 5], [7, 8, 6]]},
        {"name": "Test 5", "start": [[5, 1, 3], [2, 0, 6], [4, 7, 8]]},
    ]
    return goal, tests


# Run BFS and A* for each test, print per-test results

def run_tests():
    # Load goal + all test cases
    goal_board, test_cases = get_test_boards()
    goal_state = board_to_state(goal_board)

    print("8-PUZZLE SOLVER: BFS vs A* (Manhattan)")

    # Collect everything so we can print a final summary (and plot later)
    results = []

    for test in test_cases:
        name = test["name"]
        start_board = test["start"]
        start_state = board_to_state(start_board)

        # Simple formatting and start-state display
        print("\n")
        print(f"{name}")
        print("Start state:")
        print_board(start_board)

        # Before searching, check solvability (parity). If not solvable, skip.
        if not is_solvable(start_state, goal_state):
            print("⚠️  This start state is UNSOLVABLE (parity mismatch). Skipping.\n")
            results.append({
                "name": name,
                "solvable": False,
                "bfs": None,
                "astar": None,
            })
          
            continue

        # Run BFS baseline
        print("Running BFS...")
        bfs_res = bfs(start_state, goal_state)

        # Run A* with Manhattan heuristic
        print("Running A*...")
        astar_res = astar(start_state, goal_state)

        # Print a compact results table for this test
        print("\nRESULTS")
        print(f"{'Algorithm':<10} {'Success':<10} {'Moves':<10} {'Nodes':<12} {'Time (ms)':<10}")

        def row(label, r):
            # If fail, show '-' for moves; always show nodes and time
            if not r["success"]:
                return f"{label:<10} {str(r['success']):<10} {'-':<10} {r['nodes_expanded']:<12} {r['time']*1000:<10.2f}"
            return f"{label:<10} {str(r['success']):<10} {r['moves']:<10} {r['nodes_expanded']:<12} {r['time']*1000:<10.2f}"

        print(row("BFS", bfs_res))
        print(row("A*", astar_res))

        # Compare move counts: BFS is optimal for unit costs, so A* should match
        optimality_note = ""
        if bfs_res["success"] and astar_res["success"]:
            optimality_note = "OK" if bfs_res["moves"] == astar_res["moves"] else "DIFF"
            print(f"\nOptimality check (moves BFS vs A*): {optimality_note}")

        # Efficiency metric: how many fewer expansions A* needed than BFS
        improvement = None
        if bfs_res["success"] and astar_res["success"] and bfs_res["nodes_expanded"] > 0:
            improvement = (bfs_res["nodes_expanded"] - astar_res["nodes_expanded"]) / bfs_res["nodes_expanded"] * 100
            print(f"A* node reduction vs BFS: {improvement:.1f}%")

        # Store results for summary + plots
        results.append({
            "name": name,
            "solvable": True,
            "bfs": bfs_res,
            "astar": astar_res,
            "node_reduction_pct": improvement,
            "optimality_check": optimality_note
        })

    # Final summary table (across all tests)

    print("SUMMARY")

    print(f"{'Test':<10} {'Solvable':<10} {'BFS nodes':<12} {'A* nodes':<12} {'BFS moves':<12} {'A* moves':<12} {'Node red. %'}")
    print("-" * 72)

    for r in results:
        if not r["solvable"]:
            print(f"{r['name']:<10} {'False':<10} {'-':<12} {'-':<12} {'-':<12} {'-':<12} {'-'}")
            continue
        bfs_r = r["bfs"]
        ast_r = r["astar"]
        print(f"{r['name']:<10} {'True':<10} "
              f"{bfs_r['nodes_expanded']:<12} {ast_r['nodes_expanded']:<12} "
              f"{str(bfs_r['moves']):<12} {str(ast_r['moves']):<12} "
              f"{'-' if r['node_reduction_pct'] is None else f'{r['node_reduction_pct']:.1f}'}")

    return results


# Plotting helper (nodes + runtime)

def create_plots(results):
    """
    Optional: create plots for nodes and time.
    Skips unsolvable cases.
    """
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not available; skipping plots.")
        return

    # Only include solvable tests (because unsolvable have no bfs/astar dicts)
    filtered = [r for r in results if r.get("solvable")]
    if not filtered:
        print("No solvable results to plot.")
        return

    # Extract values for plotting
    names = [r["name"] for r in filtered]
    bfs_nodes = [r["bfs"]["nodes_expanded"] for r in filtered]
    ast_nodes = [r["astar"]["nodes_expanded"] for r in filtered]
    bfs_ms = [r["bfs"]["time"] * 1000 for r in filtered]
    ast_ms = [r["astar"]["time"] * 1000 for r in filtered]

    # Plot nodes
    plt.figure(figsize=(10, 5))
    x = range(len(names))
    width = 0.35
    plt.bar([i - width/2 for i in x], bfs_nodes, width, label="BFS")
    plt.bar([i + width/2 for i in x], ast_nodes, width, label="A*")
    plt.xticks(list(x), names)
    plt.ylabel("Nodes Expanded")
    plt.title("Nodes Expanded: BFS vs A*")
    plt.legend()
    plt.tight_layout()
    plt.savefig("nodes_comparison.png", dpi=200)
    plt.close()

    # Plot time
    plt.figure(figsize=(10, 5))
    plt.bar([i - width/2 for i in x], bfs_ms, width, label="BFS")
    plt.bar([i + width/2 for i in x], ast_ms, width, label="A*")
    plt.xticks(list(x), names)
    plt.ylabel("Time (ms)")
    plt.title("Runtime: BFS vs A*")
    plt.legend()
    plt.tight_layout()
    plt.savefig("time_comparison.png", dpi=200)
    plt.close()

    print("Saved plots: nodes_comparison.png, time_comparison.png")


if __name__ == "__main__":
    results = run_tests()
    create_plots(results)