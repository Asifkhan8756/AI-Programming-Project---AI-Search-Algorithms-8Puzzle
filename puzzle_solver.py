"""
puzzle_solver.py
8-puzzle solver algorithms (BFS and A*) + helpers.

State representation:
- A board is represented as a flat tuple of 9 ints, row-major.
  Example goal: (1,2,3,4,5,6,7,8,0) where 0 is the blank.
"""

from __future__ import annotations

# deque: BFS queue
# heapq: A* priority queue
# time: runtime measurement
from collections import deque
import heapq
import time
from typing import Dict, List, Optional, Tuple


# A single puzzle "state" is a 9-tuple
State = Tuple[int, ...]  # length 9


# State helpers (convert/print/goal check/path reconstruction)

def board_to_state(board_2d: List[List[int]]) -> State:
    """Convert 3x3 list board to flat tuple state."""
    return tuple(board_2d[r][c] for r in range(3) for c in range(3))


def state_to_board(state: State) -> List[List[int]]:
    """Convert flat tuple state to 3x3 list board."""
    return [list(state[i:i+3]) for i in range(0, 9, 3)]


def print_board(board_or_state):
    """Print either a 3x3 list board OR a flat tuple state."""
    # If it's a tuple, convert it to a 2D board first
    if isinstance(board_or_state, tuple):
        board = state_to_board(board_or_state)
    else:
        board = board_or_state

    # Print '_' for blank (0)
    for row in board:
        print(" ".join(str(x) if x != 0 else "_" for x in row))
    print()


def is_goal(state: State, goal: State) -> bool:
    """Goal test: are we at the goal configuration?"""
    return state == goal


def reconstruct_path(parent: Dict[State, Optional[State]], goal_state: State) -> List[State]:
    """Reconstruct solution path from start to goal using parent pointers."""
    # parent[child] = previous_state. Start has parent None.
    path: List[State] = []
    cur: Optional[State] = goal_state
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path


# Solvability check (important: not all 8-puzzles are solvable)

def inversion_count(state: State) -> int:
    """Count inversions ignoring the blank (0)."""
    # Flattened list without the blank
    arr = [x for x in state if x != 0]
    inv = 0
    # Count out-of-order pairs
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                inv += 1
    return inv


def is_solvable(start: State, goal: State) -> bool:
    """For 3x3 (odd width), a puzzle is solvable iff inversion parity matches goal."""
    # Same parity (even/odd) => solvable to that goal
    return (inversion_count(start) % 2) == (inversion_count(goal) % 2)


# Neighbors (legal moves) = move the blank up/down/left/right

# For an index i (0..8), its row/col are i//3, i%3
# Valid swaps for blank depend on boundaries.
def get_neighbors(state: State) -> List[State]:
    """Generate all next states by sliding a tile into the blank."""
    # Find blank position
    z = state.index(0)
    r, c = divmod(z, 3)

    # Determine which indices can swap with blank
    swaps = []

    if r > 0: swaps.append(z - 3)  # up
    if r < 2: swaps.append(z + 3)  # down
    if c > 0: swaps.append(z - 1)  # left
    if c < 2: swaps.append(z + 1)  # right

    # Create neighbor states by swapping 0 with each valid neighbor
    neighbors: List[State] = []
    for s in swaps:
        lst = list(state)
        lst[z], lst[s] = lst[s], lst[z]
        neighbors.append(tuple(lst))
    return neighbors


# Heuristic (Manhattan distance) used by A*

def build_goal_positions(goal: State) -> Dict[int, Tuple[int, int]]:
    """Map tile -> (row, col) for goal state."""
    pos = {}
    # Precompute where each tile should be in the goal
    for idx, tile in enumerate(goal):
        if tile != 0:
            pos[tile] = divmod(idx, 3)
    return pos


def manhattan_distance(state: State, goal_pos: Dict[int, Tuple[int, int]]) -> int:
    """Sum Manhattan distances of tiles from their goal positions (blank ignored)."""
    dist = 0
    # Add distance for each tile from its goal coordinate
    for idx, tile in enumerate(state):
        if tile == 0:
            continue
        r, c = divmod(idx, 3)
        gr, gc = goal_pos[tile]
        dist += abs(r - gr) + abs(c - gc)
    return dist


# Common result format used by BFS and A*

def _result(success: bool,
            path: Optional[List[State]],
            nodes_expanded: int,
            elapsed_s: float) -> Dict:
    # moves = path length - 1 (each edge is one move)
    moves = (len(path) - 1) if (success and path is not None) else None
    return {
        "success": success,
        "path": path,
        "moves": moves,
        "nodes_expanded": nodes_expanded,
        "time": elapsed_s,
    }


# BFS (uninformed, but optimal here since each move cost = 1)

def bfs(start_board, goal_board) -> Dict:
    """
    Breadth-First Search (optimal for uniform step cost).
    Accepts either 3x3 boards or flat tuple states.
    """
    start_time = time.time()

    # Allow either already-flat tuples or 3x3 boards
    start = start_board if isinstance(start_board, tuple) else board_to_state(start_board)
    goal = goal_board if isinstance(goal_board, tuple) else board_to_state(goal_board)

    # Early exit if parity says it’s impossible
    if not is_solvable(start, goal):
        return _result(False, None, 0, time.time() - start_time)

    # BFS frontier + visited + parent pointers (for path reconstruction)
    q = deque([start])
    parent: Dict[State, Optional[State]] = {start: None}
    visited = {start}

    nodes_expanded = 0

    # Pop in FIFO order => level-by-level expansion
    while q:
        cur = q.popleft()
        nodes_expanded += 1

        if is_goal(cur, goal):
            path = reconstruct_path(parent, cur)
            return _result(True, path, nodes_expanded, time.time() - start_time)

        # Expand neighbors and enqueue unseen states
        for nxt in get_neighbors(cur):
            if nxt not in visited:
                visited.add(nxt)
                parent[nxt] = cur
                q.append(nxt)

    return _result(False, None, nodes_expanded, time.time() - start_time)


# A* (informed search using f = g + h with Manhattan heuristic)

def astar(start_board, goal_board) -> Dict:
    """
    A* search with Manhattan distance heuristic.
    With an admissible/consistent heuristic, A* is optimal.
    Accepts either 3x3 boards or flat tuple states.
    """
    start_time = time.time()

    start = start_board if isinstance(start_board, tuple) else board_to_state(start_board)
    goal = goal_board if isinstance(goal_board, tuple) else board_to_state(goal_board)

    if not is_solvable(start, goal):
        return _result(False, None, 0, time.time() - start_time)

    goal_pos = build_goal_positions(goal)

    # priority queue items: (f, tie_breaker, state)
    pq = []
    tie = 0

    # g_cost stores best known g(n) for each state
    g_cost: Dict[State, int] = {start: 0}
    parent: Dict[State, Optional[State]] = {start: None}
    closed = set()  # expanded states

    # Start with f = h(start) since g(start)=0
    h0 = manhattan_distance(start, goal_pos)
    heapq.heappush(pq, (h0, tie, start))
    tie += 1

    nodes_expanded = 0

    while pq:
        # Pop the state with the smallest f value
        f, _, cur = heapq.heappop(pq)

        # Skip duplicates already expanded
        if cur in closed:
            continue
        closed.add(cur)
        nodes_expanded += 1

        if is_goal(cur, goal):
            path = reconstruct_path(parent, cur)
            return _result(True, path, nodes_expanded, time.time() - start_time)

        cur_g = g_cost[cur]

        for nxt in get_neighbors(cur):
            if nxt in closed:
                continue

            # Each move costs 1, so g increases by 1
            tentative_g = cur_g + 1
            if nxt not in g_cost or tentative_g < g_cost[nxt]:
                # Found a better route to nxt
                g_cost[nxt] = tentative_g
                parent[nxt] = cur
                h = manhattan_distance(nxt, goal_pos)
                heapq.heappush(pq, (tentative_g + h, tie, nxt))
                tie += 1

    return _result(False, None, nodes_expanded, time.time() - start_time)


# Optional: print the whole solution path

def print_solution(path: List[State]) -> None:
    if not path:
        print("No solution path.")
        return
    print(f"Solution found in {len(path) - 1} moves:")
    for i, state in enumerate(path):
        print(f"\nStep {i}:")
        print_board(state)