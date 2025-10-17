# # arc_loader.py
# import numpy as np
# from solver import CSP, adjacent_constraint

# def load_example_task():
#     input_grid = np.array([
#         [0, 1, 0],
#         [1, 0, 1],
#         [0, 1, 0]
#     ])

#     # Each cell in the output grid is a CSP variable
#     variables = [(i, j) for i in range(3) for j in range(3)]

#     # Domain: only colors seen in input
#     colors = list(np.unique(input_grid))
#     domains = {var: colors.copy() for var in variables}

#     # Add adjacency constraints
#     constraints = []
#     for (x, y) in variables:
#         for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
#             nx, ny = x + dx, y + dy
#             if 0 <= nx < 3 and 0 <= ny < 3:
#                 constraints.append(((x, y), (nx, ny), adjacent_constraint))

#     return CSP(variables, domains, constraints), input_grid

# arc_loader.py

# import json
# import os
# import numpy as np
# from solver import CSP, adjacent_constraint

# def load_arc_task(task_path):
#     """Load a single ARC task JSON and prepare its CSP structure."""
#     with open(task_path, 'r') as f:
#         task = json.load(f)

#     # Use first train pair as example (you can loop later)
#     train_pair = task["train"][0]
#     input_grid = np.array(train_pair["input"])
#     output_grid = np.array(train_pair["output"])

#     h, w = input_grid.shape
#     variables = [(i, j) for i in range(h) for j in range(w)]

#     # Domain: unique colors seen in input (and maybe output)
#     colors = list(np.unique(np.concatenate([input_grid.flatten(),
#                                             output_grid.flatten()])))
#     domains = {var: colors.copy() for var in variables}

#     # Constraints: simple adjacency constraint
#     constraints = []
#     for (x, y) in variables:
#         for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
#             nx, ny = x + dx, y + dy
#             if 0 <= nx < h and 0 <= ny < w:
#                 constraints.append(((x, y), (nx, ny), adjacent_constraint))

#     return CSP(variables, domains, constraints), input_grid, output_grid


# def load_dataset(dataset_dir, limit=None):
#     """Iterate over all ARC JSON tasks in a directory."""
#     task_files = [f for f in os.listdir(dataset_dir) if f.endswith(".json")]
#     if limit:
#         task_files = task_files[:limit]

#     for fname in task_files:
#         yield os.path.join(dataset_dir, fname)


import json
import os
import numpy as np
from solver import CSP

# Add some constraints
def adjacent_constraint(var1, val1, var2, val2):
    (x1, y1), (x2, y2) = var1, var2
    if abs(x1 - x2) + abs(y1 - y2) == 1:
        return val1 != val2
    return True
def row_unique_constraint(var1, val1, var2, val2):
    (x1, y1), (x2, y2) = var1, var2
    if x1 == x2:
        return val1 != val2
    return True

def col_unique_constraint(var1, val1, var2, val2):
    (x1, y1), (x2, y2) = var1, var2
    if y1 == y2:
        return val1 != val2
    return True

def block_constraint(var1, val1, var2, val2):
    (x1, y1), (x2, y2) = var1, var2
    if abs(x1 - x2) <= 1 and abs(y1 - y2) <= 1 and var1 != var2:
        return val1 != val2
    return True

def color_frequency_constraint(var1, val1, var2, val2, assignment, max_count):
    # ensures no color exceeds max_count in assignment
    count = sum(v == val1 for v in assignment.values())
    return count < max_count

# Wrapper for color_frequency_constraint
def make_color_freq_pairwise(max_count):
    def constraint(var1, val1, var2, val2, assignment=None):
        # assignment is passed when checking consistency
        if assignment is None:
            assignment = {}
        return color_frequency_constraint(var1, val1, var2, val2, assignment, max_count)
    return constraint


def load_arc_task(task_path):
    """Load a single ARC task JSON and prepare its CSP with richer constraints."""
    with open(task_path, 'r') as f:
        task = json.load(f)

    # Use first train pair as example
    train_pair = task["train"][0]
    input_grid = np.array(train_pair["input"])
    output_grid = np.array(train_pair["output"])

    h, w = input_grid.shape
    variables = [(i, j) for i in range(h) for j in range(w)]

    # Domain: all unique colors in input and output
    colors = list(np.unique(np.concatenate([input_grid.flatten(),
                                            output_grid.flatten()])))
    domains = {var: colors.copy() for var in variables}

    # Build constraints
    constraints = []

    # 1️⃣ Adjacency constraints
    # for (x, y) in variables:
    #     for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
    #         nx, ny = x + dx, y + dy
    #         if 0 <= nx < h and 0 <= ny < w:
    #             constraints.append(((x, y), (nx, ny), adjacent_constraint))

    # # 2️⃣ Row uniqueness
    # for row in range(h):
    #     row_vars = [(row, col) for col in range(w)]
    #     for i, v1 in enumerate(row_vars):
    #         for v2 in row_vars[i+1:]:
    #             constraints.append((v1, v2, row_unique_constraint))

    # # 3️⃣ Column uniqueness
    # for col in range(w):
    #     col_vars = [(row, col) for row in range(h)]
    #     for i, v1 in enumerate(col_vars):
    #         for v2 in col_vars[i+1:]:
    #             constraints.append((v1, v2, col_unique_constraint))

    # 4️⃣ Optional 2x2 block constraint
    for v1 in variables:
        for v2 in variables:
            if v1 != v2:
                constraints.append((v1, v2, block_constraint))

    max_count = 5  # example: no color appears more than 5 times
    for var1 in variables:
        for var2 in variables:
            if var1 != var2:
                constraints.append((var1, var2, make_color_freq_pairwise(max_count)))


    return CSP(variables, domains, constraints), input_grid, output_grid


def load_dataset(dataset_dir, limit=None):
    """Iterate over all ARC JSON tasks in a directory."""
    task_files = [f for f in os.listdir(dataset_dir) if f.endswith(".json")]
    if limit:
        task_files = task_files[:limit]

    for fname in task_files:
        yield os.path.join(dataset_dir, fname)
