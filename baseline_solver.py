# baseline_solver.py




# def backtrack_baseline(assignment, variables, domains, grid_size, stats):
#     """Plain backtracking without MRV or forward checking."""
#     if len(assignment) == len(variables):
#         return assignment

#     var = variables[len(assignment)]  # fixed order, no MRV
#     for value in domains[var]:
#         stats["nodes"] += 1
#         if is_valid_simple(var, value, assignment, grid_size):
#             assignment[var] = value
#             result = backtrack_baseline(assignment, variables, domains, grid_size, stats)
#             if result is not None:
#                 return result
#             del assignment[var]
#     return None



