class CSP:
    def __init__(self, variables, domains, constraints):
        """
        variables: list of variable identifiers (e.g., (x, y) tuples)
        domains: dict mapping var -> list of allowed values
        constraints: list of (var1, var2, constraint_fn)
        """
        self.variables = variables
        self.domains = domains
        self.constraints = constraints


def select_unassigned_variable(assignment, csp):
    unassigned = [v for v in csp.variables if v not in assignment]
    return min(unassigned, key=lambda var: len(csp.domains[var]))


def is_consistent(var, value, assignment, csp):
    for (v1, v2, constraint) in csp.constraints:
        if v1 == var and v2 in assignment:
            if not constraint(var, value, v2, assignment[v2]):
                return False
        elif v2 == var and v1 in assignment:
            if not constraint(v1, assignment[v1], var, value):
                return False
    return True

def is_consistent_with_constraints(var, value, assignment, constraints):
    """
    Check if assigning `value` to `var` satisfies all constraints
    in the current assignment.
    """
    for (v1, v2, constraint_fn) in constraints:
        if v1 == var and v2 in assignment:
            if not constraint_fn(var, value, v2, assignment[v2]):
                return False
        elif v2 == var and v1 in assignment:
            if not constraint_fn(v1, assignment[v1], var, value):
                return False
    return True

# def count_color_constraint(var1, val1, var2, val2, target_count=2, color=1, assignment={}):
#     # Counts color occurrences in row/column
#     row1 = [v for v in assignment if v[0] == var1[0]]
#     row_count = sum(assignment[r] == color for r in row1) + (val1 == color)
#     return row_count <= target_count





# solver.py
def forward_check(var, value, csp):
    inferences = {}
    for (v1, v2, constraint) in csp.constraints:
        neighbor = None
        if v1 == var:
            neighbor = v2
        elif v2 == var:
            neighbor = v1

        if neighbor and value in csp.domains[neighbor]:
            # If constraint disallows this value, remove it
            if not constraint(var, value, neighbor, value):
                inferences.setdefault(neighbor, []).append(value)
                csp.domains[neighbor].remove(value)
    return inferences


def restore_domains(csp, inferences):
    for var, values in inferences.items():
        csp.domains[var].extend(values)


# Implement back tracking
# def backtrack(assignment, csp, stats):
#     if len(assignment) == len(csp.variables):
#         return assignment

#     var = select_unassigned_variable(assignment, csp)

#     for value in list(csp.domains[var]):
#         stats["nodes"] += 1
#         if is_consistent(var, value, assignment, csp):
#             assignment[var] = value
#             inferences = forward_check(var, value, csp)
#             result = backtrack(assignment, csp, stats)
#             if result is not None:
#                 return result
#             del assignment[var]
#             restore_domains(csp, inferences)
#     return None
def backtrack(assignment, csp, stats, trace):
    if len(assignment) == len(csp.variables):
        return assignment

    var = select_unassigned_variable(assignment, csp)
    trace.append(var)  # record expansion order

    for value in list(csp.domains[var]):
        stats["nodes"] += 1
        if is_consistent(var, value, assignment, csp):
            assignment[var] = value
            inferences = forward_check(var, value, csp)
            result = backtrack(assignment, csp, stats, trace)
            if result is not None:
                return result
            del assignment[var]
            restore_domains(csp, inferences)
    return None


# def backtrack_local_search(csp, max_iters=1000):
#     # Simple hill-climbing for CSPs
#     import random
#     current = {v: random.choice(csp.domains[v]) for v in csp.variables}
#     best = current.copy()
#     for _ in range(max_iters):
#         conflicts = [(v1, v2) for (v1, v2, cons) in csp.constraints
#                      if not cons(v1, current[v1], v2, current[v2])]
#         if not conflicts:
#             return current  # Solved
#         # Pick a conflicted variable and reassign randomly
#         v1, _ = random.choice(conflicts)
#         current[v1] = random.choice(csp.domains[v1])
#     return None

# def backtrack_local_search(assignment, csp, stats, trace, max_iters=1000):
#     """
#     Local search solver for CSPs (hill-climbing / min-conflicts style)
#     - assignment: initial (possibly empty) variable assignment
#     - csp: CSP object with variables, domains, and constraints
#     - stats: dict for tracking {"nodes": int}
#     - trace: list to record variable update order
#     """
#     import random

#     # Initialize a complete random assignment
#     current = assignment.copy()
#     for v in csp.variables:
#         if v not in current:
#             current[v] = random.choice(csp.domains[v])

#     stats["nodes"] = 0
#     best = current.copy()

#     for _ in range(max_iters):
#         stats["nodes"] += 1  # count one local move

#         # Find all conflicting variable pairs
#         conflicts = [(v1, v2) for (v1, v2, cons) in csp.constraints
#                      if not cons(v1, current[v1], v2, current[v2])]

#         if not conflicts:
#             # Solved!
#             return current

#         # Pick one conflicted variable to change
#         v1, _ = random.choice(conflicts)
#         trace.append(v1)

#         # Choose a value from its domain that minimizes conflicts
#         best_val = None
#         min_conflicts = float("inf")

#         for val in csp.domains[v1]:
#             # Count number of violated constraints if v1 = val
#             current[v1] = val
#             num_conflicts = sum(
#                 not cons(v1, current[v1], v2, current[v2])
#                 for (v1_, v2, cons) in csp.constraints
#                 if v1_ == v1 or v2 == v1
#             )

#             if num_conflicts < min_conflicts:
#                 min_conflicts = num_conflicts
#                 best_val = val

#         # Assign best value
#         current[v1] = best_val

#     # No solution found after max_iters
#     return None


import random

# def backtrack_local_search(assignment, csp, stats, trace,
#                            max_iters=1000, restarts=10):
#     """
#     Local search CSP solver with random restarts (Min-Conflicts style).
#     Signature matches backtrack(assignment, csp, stats, trace).

#     Parameters
#     ----------
#     assignment : dict
#         Initial (possibly empty) variable assignment.
#     csp : CSP
#         CSP instance with variables, domains, constraints.
#     stats : dict
#         Tracks {"nodes": int}.
#     trace : list
#         Records variable update order for visualization.
#     max_iters : int
#         Number of hill-climbing steps per restart.
#     restarts : int
#         How many random restarts to attempt before giving up.
#     """
#     stats["nodes"] = 0
#     best_solution = None

#     for restart in range(restarts):
#         # --- initialize random complete assignment
#         current = assignment.copy()
#         for v in csp.variables:
#             if v not in current:
#                 current[v] = random.choice(csp.domains[v])

#         for _ in range(max_iters):
#             stats["nodes"] += 1
#             # find all constraint violations
#             conflicts = [(v1, v2) for (v1, v2, cons) in csp.constraints
#                          if not cons(v1, current[v1], v2, current[v2])]

#             if not conflicts:
#                 # solved!
#                 return current

#             # pick one conflicted variable
#             v1, _ = random.choice(conflicts)
#             trace.append(v1)

#             # choose value that minimizes conflicts
#             best_val = None
#             min_conflicts = float("inf")
#             for val in csp.domains[v1]:
#                 current[v1] = val
#                 num_conflicts = sum(
#                     not cons(v1a, current[v1a], v2a, current[v2a])
#                     for (v1a, v2a, cons) in csp.constraints
#                     if v1a == v1 or v2a == v1
#                 )
#                 if num_conflicts < min_conflicts:
#                     min_conflicts = num_conflicts
#                     best_val = val
#             current[v1] = best_val

#         # restart if not solved
#         if best_solution is None or random.random() < 0.5:
#             best_solution = current.copy()
#         print(f"🔁 Restart {restart+1}/{restarts} (unsolved)")

#     return best_solution if best_solution else None

import numpy as np

def backtrack_local_search(assignment, csp, stats, trace,
                           max_iters=1000, restarts=10):
    """
    Local search CSP solver with random restarts (Min-Conflicts style)
    that enforces all CSP constraints.
    Parameters
    ----------
    assignment : dict
        Initial (possibly empty) variable assignment.
    csp : CSP
        CSP instance with variables, domains, constraints.
    stats : dict
        Tracks {"nodes": int}.
    trace : list
        Records variable update order for visualization.
    max_iters : int
        Number of hill-climbing steps per restart.
    restarts : int
        How many random restarts to attempt before giving up.
    """
    stats["nodes"] = 0
    best_solution = None

    def count_conflicts(var, val, assignment):
        """Count constraint violations for this variable."""
        num_conflicts = sum(
            not cons(var1, assignment.get(var1, val1), var2, assignment.get(var2, val2))
            for (var1, var2, cons) in csp.constraints
            if var1 == var or var2 == var
            for val1 in [assignment.get(var1, val)]  # use current or candidate
            for val2 in [assignment.get(var2, val)]
        )
        return num_conflicts

    for restart in range(restarts):
        # --- initialize random complete assignment
        current = assignment.copy()
        for v in csp.variables:
            if v not in current:
                current[v] = np.random.choice(csp.domains[v])

        for _ in range(max_iters):
            stats["nodes"] += 1

            # Find all conflicted variables
            conflicts = []
            for (v1, v2, cons) in csp.constraints:
                if not cons(v1, current[v1], v2, current[v2]):
                    conflicts.append((v1, v2))
            if not conflicts:
                return current

            # Pick a random conflicted variable
            v, _ = conflicts[np.random.randint(len(conflicts))]
            trace.append(v)

            # Choose value that minimizes conflicts
            best_val = current[v]
            min_conflicts = float("inf")
            for val in csp.domains[v]:
                current[v] = val
                conf_count = sum(
                    not cons(v1, current[v1], v2, current[v2])
                    for (v1, v2, cons) in csp.constraints
                    if v1 == v or v2 == v
                )
                if conf_count < min_conflicts:
                    min_conflicts = conf_count
                    best_val = val
            current[v] = best_val

        # Keep best solution seen so far
        if best_solution is None or np.random.rand() < 0.5:
            best_solution = current.copy()
        print(f"🔁 Restart {restart+1}/{restarts} (unsolved)")

    return best_solution if best_solution else None


# The following constraint checker should be generalized
def is_valid_simple(var, value, assignment, grid_size):
    """Check if placing value violates adjacent cell rule."""
    x, y = var
    for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
        nx, ny = x + dx, y + dy
        if (nx, ny) in assignment and assignment[(nx, ny)] == value:
            return False
    return True

# def backtrack_baseline(assignment, variables, domains, grid_size, stats, trace):
#     if len(assignment) == len(variables):
#         return assignment

#     var = variables[len(assignment)]  # fixed order
#     trace.append(var)  # record expansion order

#     for value in domains[var]:
#         stats["nodes"] += 1
#         if is_valid_simple(var, value, assignment, grid_size):
#             assignment[var] = value
#             result = backtrack_baseline(assignment, variables, domains, grid_size, stats, trace)
#             if result is not None:
#                 return result
#             del assignment[var]
#     return None

# def backtrack_baseline(assignment, variables, domains, grid_size, stats, trace, csp):
#     """
#     Backtracking solver using a fixed variable order and arbitrary constraints.
    
#     Parameters
#     ----------
#     assignment : dict
#         Current partial assignment {var: value}.
#     variables : list
#         Ordered list of variables.
#     domains : dict
#         Mapping var -> list of possible values.
#     grid_size : tuple
#         Grid dimensions (h, w).
#     stats : dict
#         Tracks number of nodes expanded.
#     trace : list
#         Records variable expansion order.
#     constraints : list
#         List of (var1, var2, constraint_fn) to enforce.
#     """
#     if len(assignment) == len(variables):
#         return assignment

#     var = variables[len(assignment)]  # fixed order
#     trace.append(var)  # record expansion order

#     for value in domains[var]:
#         stats["nodes"] += 1
#         if is_consistent(var, value, assignment, csp):
#             assignment[var] = value
#             result = backtrack_baseline(assignment, variables, domains, grid_size, stats, trace, csp)
#             if result is not None:
#                 return result
#             del assignment[var]
#     return None

def backtrack_baseline(assignment, csp, stats, trace):
    """
    Baseline backtracking solver using a fixed variable order and CSP constraints.

    Parameters
    ----------
    assignment : dict
        Current partial assignment {var: value}.
    csp : CSP
        CSP object with variables, domains, and constraints.
    stats : dict
        Tracks number of nodes expanded.
    trace : list
        Records variable expansion order.
    """
    if len(assignment) == len(csp.variables):
        return assignment

    # Fixed variable order
    var = csp.variables[len(assignment)]
    trace.append(var)

    for value in csp.domains[var]:
        stats["nodes"] += 1
        if is_consistent(var, value, assignment, csp):
            assignment[var] = value
            result = backtrack_baseline(assignment, csp, stats, trace)
            if result is not None:
                return result
            del assignment[var]

    return None
