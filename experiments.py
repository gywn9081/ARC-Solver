# # # experiments.py
# # import time
# # import csv
# # import matplotlib.pyplot as plt
# # import numpy as np
# # from solver import backtrack
# # from arc_loader import load_example_task

# # def run_experiment():
# #     csp, input_grid = load_example_task()

# #     stats = {"nodes": 0}
# #     start = time.time()
# #     result = backtrack({}, csp, stats)
# #     elapsed = time.time() - start

# #     print("Solved:", result is not None)
# #     print("Nodes explored:", stats["nodes"])
# #     print("Time (s):", elapsed)

# #     # Log to CSV
# #     with open("report_data.csv", "a", newline="") as f:
# #         writer = csv.writer(f)
# #         writer.writerow(["example_task", "MRV+FC", elapsed, stats["nodes"], result is not None])

# #     # Visualize (if solved)
# #     if result:
# #         out = np.zeros_like(input_grid)
# #         for (x, y), val in result.items():
# #             out[x, y] = val

# #         plt.subplot(1, 2, 1)
# #         plt.imshow(input_grid)
# #         plt.title("Input Grid")

# #         plt.subplot(1, 2, 2)
# #         plt.imshow(out)
# #         plt.title("Solved Output")
# #         plt.show()

# # import matplotlib.pyplot as plt
# # import numpy as np
# # from matplotlib import cm

# # def visualize_trace(trace, grid_size, title):
# #     trace_order = {var: i+1 for i, var in enumerate(trace)}
# #     order_grid = np.zeros(grid_size, dtype=int)
# #     for (x, y), order in trace_order.items():
# #         order_grid[x, y] = order

# #     plt.imshow(order_grid, cmap=cm.viridis)
# #     for (x, y), order in trace_order.items():
# #         plt.text(y, x, str(order), ha='center', va='center', color='white', fontsize=10)

# #     plt.title(title)
# #     plt.axis('off')
# #     plt.show()


# # # Run baseline solver to compare gains to
# # from baseline_solver import backtrack_baseline

# # def run_baseline():
# #     from arc_loader import load_example_task
# #     csp, input_grid = load_example_task()
# #     variables = csp.variables
# #     domains = {v: csp.domains[v].copy() for v in variables}

# #     stats = {"nodes": 0}
# #     start = time.time()
# #     result = backtrack_baseline({}, variables, domains, grid_size=(3,3), stats=stats)
# #     elapsed = time.time() - start

# #     print("Baseline solved:", result is not None)
# #     print("Baseline nodes:", stats["nodes"])
# #     print("Baseline time (s):", elapsed)

# #     with open("report_data.csv", "a", newline="") as f:
# #         writer = csv.writer(f)
# #         writer.writerow(["example_task", "Baseline", elapsed, stats["nodes"], result is not None])


# # def run_experiment():
# #     csp, input_grid = load_example_task()

# #     # CSP-based solver
# #     stats_csp = {"nodes": 0}
# #     trace_csp = []
# #     backtrack({}, csp, stats_csp, trace_csp)
# #     visualize_trace(trace_csp, input_grid.shape, "CSP Solver (MRV+FC) Expansion Order")

# #     # Baseline solver
# #     from baseline_solver import backtrack_baseline
# #     variables = csp.variables
# #     domains = {v: csp.domains[v].copy() for v in variables}
# #     stats_base = {"nodes": 0}
# #     trace_base = []
# #     backtrack_baseline({}, variables, domains, input_grid.shape, stats_base, trace_base)
# #     visualize_trace(trace_base, input_grid.shape, "Baseline Expansion Order")

# #     print("CSP Nodes:", stats_csp["nodes"])
# #     print("Baseline Nodes:", stats_base["nodes"])


# # if __name__ == "__main__":
# #     run_experiment()
# #     # run_baseline()

# import time
# import csv
# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib import cm

# from arc_loader import load_example_task
# from solver import backtrack
# from baseline_solver import backtrack_baseline


# def visualize_trace(trace, grid_size, title):
#     """Show the order in which each variable was expanded."""
#     trace_order = {var: i+1 for i, var in enumerate(trace)}
#     order_grid = np.zeros(grid_size, dtype=int)
#     for (x, y), order in trace_order.items():
#         order_grid[x, y] = order

#     plt.imshow(order_grid, cmap=cm.viridis)
#     for (x, y), order in trace_order.items():
#         plt.text(y, x, str(order), ha='center', va='center', color='white', fontsize=10)

#     plt.title(title)
#     plt.axis('off')
#     plt.show()


# def run_experiment():
#     # === Load ARC-style task ===
#     csp, input_grid = load_example_task()
#     grid_size = input_grid.shape
#     variables = csp.variables
#     domains_copy = {v: csp.domains[v].copy() for v in variables}

#     # =============================
#     # 1️⃣ Baseline Solver Run
#     # =============================
#     stats_base = {"nodes": 0}
#     trace_base = []
#     start = time.time()
#     result_base = backtrack_baseline({}, variables, domains_copy, grid_size, stats_base, trace_base)
#     time_base = time.time() - start

#     print("\n--- Baseline Solver ---")
#     print("Solved:", result_base is not None)
#     print("Nodes explored:", stats_base["nodes"])
#     print("Time (s):", round(time_base, 4))

#     visualize_trace(trace_base, grid_size, "Baseline Expansion Order")

#     # =============================
#     # 2️⃣ CSP Solver (MRV + FC)
#     # =============================
#     stats_csp = {"nodes": 0}
#     trace_csp = []
#     start = time.time()
#     result_csp = backtrack({}, csp, stats_csp, trace_csp)
#     time_csp = time.time() - start

#     print("\n--- CSP Solver (MRV + FC) ---")
#     print("Solved:", result_csp is not None)
#     print("Nodes explored:", stats_csp["nodes"])
#     print("Time (s):", round(time_csp, 4))

#     visualize_trace(trace_csp, grid_size, "CSP Solver (MRV + FC) Expansion Order")

#     # =============================
#     # 3️⃣ Log results to CSV
#     # =============================
#     header = ["task", "method", "time_s", "nodes", "solved"]
#     rows = [
#         ["example_task", "Baseline", time_base, stats_base["nodes"], result_base is not None],
#         ["example_task", "MRV+FC", time_csp, stats_csp["nodes"], result_csp is not None]
#     ]

#     try:
#         with open("report_data.csv", "x", newline="") as f:
#             writer = csv.writer(f)
#             writer.writerow(header)
#             writer.writerows(rows)
#     except FileExistsError:
#         with open("report_data.csv", "a", newline="") as f:
#             writer = csv.writer(f)
#             writer.writerows(rows)

#     print("\n✅ Results saved to report_data.csv")


# if __name__ == "__main__":
#     run_experiment()


# Show the arc outputs
def visualize_arc_task(fname, input_grid, outputs, expected_output, solver_names):
    """
    Visualize ARC task: input, solver outputs, and expected output.

    Parameters
    ----------
    fname : str
        Task filename.
    input_grid : 2D array
        ARC puzzle input.
    outputs : list of 2D arrays
        Each solver's output grid.
    expected_output : 2D array
        True output grid.
    solver_names : list of str
        Names of solvers corresponding to outputs.
    """
    n_solvers = len(outputs)
    total_plots = n_solvers + 2  # input + solvers + expected
    fig, axes = plt.subplots(1, total_plots, figsize=(3*total_plots, 3))
    grids = [input_grid] + outputs + [expected_output]
    labels = ["Input"] + solver_names + ["Expected"]

    cmap = plt.cm.tab20
    vmax = max(np.max(g) for g in grids)

    for ax, grid, label in zip(axes, grids, labels):
        ax.imshow(grid, cmap=cmap, vmin=0, vmax=vmax)
        ax.set_title(label)
        ax.set_xticks([])
        ax.set_yticks([])

    fig.suptitle(f"ARC Task: {fname}", fontsize=16)
    plt.tight_layout()
    plt.show()


import pandas as pd

def summarize_results(csv_path="report_data.csv"):
    df = pd.read_csv(csv_path)
    summary = (
        df.groupby("method")
          .agg(tasks_solved=("solved", "sum"),
               total_tasks=("solved", "count"),
               mean_time=("time_s", "mean"),
               mean_nodes=("nodes", "mean"))
          .reset_index()
    )
    summary["accuracy_%"] = 100 * summary["tasks_solved"] / summary["total_tasks"]
    print("\n=== Summary Statistics ===")
    print(summary.to_string(index=False))
    summary.to_csv("summary_results.csv", index=False)



import time
import csv
import os
import numpy as np
# Comment out plotting imports unless you want visualization
import matplotlib.pyplot as plt
from matplotlib import cm

from arc_loader import load_arc_task, load_dataset
from solver import backtrack, backtrack_baseline, backtrack_local_search

# def run_experiment_on_dataset(dataset_dir="data/training", limit=None, visualize=False):
#     """Run both solvers on all tasks in a given dataset directory."""
#     results = []
#     task_files = [f for f in os.listdir(dataset_dir) if f.endswith(".json")]
#     if limit:
#         task_files = task_files[:limit]

#     print(f"Running experiments on {len(task_files)} tasks from {dataset_dir}...\n")

#     for fname in task_files:
#         task_path = os.path.join(dataset_dir, fname)
#         try:
#             csp, input_grid, expected = load_arc_task(task_path)
#         except Exception as e:
#             print(f"⚠️ Skipping {fname} due to load error: {e}")
#             continue

#         grid_size = input_grid.shape
#         variables = csp.variables
#         domains_copy = {v: csp.domains[v].copy() for v in variables}

#         # === 1️⃣ Baseline Solver ===
#         stats_base = {"nodes": 0}
#         start = time.time()
#         result_base = backtrack_baseline({}, variables, domains_copy, grid_size, stats_base, trace=[])
#         time_base = time.time() - start
#         solved_base = result_base is not None

#         # === 2️⃣ CSP Solver (MRV + FC) ===
#         stats_csp = {"nodes": 0}
#         start = time.time()
#         result_csp = backtrack({}, csp, stats_csp, trace=[])
#         time_csp = time.time() - start
#         solved_csp = result_csp is not None

#         # === 3️⃣ Local Search Solver ===
#         stats_ls = {"nodes": 0}
#         # trace_ls = []
#         start = time.time()
#         result_ls = backtrack_local_search({}, csp, stats_ls, trace=[], max_iters=200)
#         time_ls = time.time() - start
#         solved_ls = result_ls is not None

#         # === 3️⃣ Local Search + Random Restarts ===
#         stats_lsr = {"nodes": 0}
#         trace_lsr = []
#         start = time.time()
#         result_lsr = backtrack_local_search({}, csp, stats_lsr, trace_lsr,
#                                         max_iters=200, restarts=5)
#         time_lsr = time.time() - start
#         solved_lsr = result_ls is not None

#         # === 3️⃣ Record results ===
#         results.append([fname, "Baseline", time_base, stats_base["nodes"], solved_base])
#         results.append([fname, "MRV+FC", time_csp, stats_csp["nodes"], solved_csp])
#         results.append([fname, "Local Search", time_ls, stats_ls["nodes"], solved_ls])
#         results.append([fname, "LocalSearch+Restart", time_lsr, stats_lsr["nodes"], solved_lsr])

#         print(f"{fname}: Baseline={solved_base}, MRV+FC={solved_csp}, Local Search={solved_ls}, Local Search + Restart={solved_lsr}")


#     # === 4️⃣ Save to CSV ===
#     header = ["task", "method", "time_s", "nodes", "solved"]
#     csv_path = "report_data.csv"
#     file_exists = os.path.exists(csv_path)

#     with open(csv_path, "a", newline="") as f:
#         writer = csv.writer(f)
#         if not file_exists:
#             writer.writerow(header)
#         writer.writerows(results)

#     print(f"\n✅ All results saved to {csv_path}")
#     print(f"Tasks processed: {len(task_files)}")

#     summarize_results()


def run_experiment_on_dataset(dataset_dir="data/training", limit=None, visualize=False):
    """Run solvers on ARC dataset and optionally visualize input/output vs expected."""
    results = []
    task_files = [f for f in os.listdir(dataset_dir) if f.endswith(".json")]
    if limit:
        task_files = task_files[:limit]

    print(f"Running experiments on {len(task_files)} tasks from {dataset_dir}...\n")

    for fname in task_files:
        task_path = os.path.join(dataset_dir, fname)
        try:
            csp, input_grid, expected = load_arc_task(task_path)
        except Exception as e:
            print(f"⚠️ Skipping {fname} due to load error: {e}")
            continue

        grid_size = input_grid.shape
        variables = csp.variables
        domains_copy = {v: csp.domains[v].copy() for v in variables}

        # === 1️⃣ Baseline Solver ===
        stats_base = {"nodes": 0}
        start = time.time()
        result_base = backtrack_baseline({}, csp, stats_base, trace=[])
        time_base = time.time() - start
        solved_base = result_base is not None
        output_base = np.zeros_like(input_grid)
        if result_base:
            for (i,j), val in result_base.items():
                output_base[i,j] = val

        # === 2️⃣ MRV + FC ===
        stats_csp = {"nodes": 0}
        start = time.time()
        result_csp = backtrack({}, csp, stats_csp, trace=[])
        time_csp = time.time() - start
        solved_csp = result_csp is not None
        output_csp = np.zeros_like(input_grid)
        if result_csp:
            for (i,j), val in result_csp.items():
                output_csp[i,j] = val

        # === 3️⃣ Local Search ===
        stats_ls = {"nodes": 0}
        start = time.time()
        result_ls = backtrack_local_search({}, csp, stats_ls, trace=[], max_iters=200)
        time_ls = time.time() - start
        solved_ls = result_ls is not None
        output_ls = np.zeros_like(input_grid)
        if result_ls:
            for (i,j), val in result_ls.items():
                output_ls[i,j] = val

        # === 4️⃣ Local Search + Restarts ===
        stats_lsr = {"nodes": 0}
        trace_lsr = []
        start = time.time()
        result_lsr = backtrack_local_search({}, csp, stats_lsr, trace_lsr,
                                            max_iters=200, restarts=5)
        time_lsr = time.time() - start
        solved_lsr = result_lsr is not None
        output_lsr = np.zeros_like(input_grid)
        if result_lsr:
            for (i,j), val in result_lsr.items():
                output_lsr[i,j] = val

        # === 5️⃣ Record results ===
        results.append([fname, "Baseline", time_base, stats_base["nodes"], solved_base])
        results.append([fname, "MRV+FC", time_csp, stats_csp["nodes"], solved_csp])
        results.append([fname, "Local Search", time_ls, stats_ls["nodes"], solved_ls])
        results.append([fname, "LocalSearch+Restart", time_lsr, stats_lsr["nodes"], solved_lsr])

        print(f"{fname}: Baseline={solved_base}, MRV+FC={solved_csp}, Local Search={solved_ls}, Local Search + Restart={solved_lsr}")

        # === 6️⃣ Visualization ===
        if visualize:
            visualize_arc_task(
                fname,
                input_grid,
                outputs=[output_base, output_csp, output_ls, output_lsr],
                expected_output=expected,
                solver_names=["Baseline", "MRV+FC", "Local Search", "Local Search+Restart"]
            )

    # === 7️⃣ Save results to CSV ===
    header = ["task", "method", "time_s", "nodes", "solved"]
    csv_path = "report_data.csv"
    file_exists = os.path.exists(csv_path)
    with open(csv_path, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(header)
        writer.writerows(results)

    print(f"\n✅ All results saved to {csv_path}")
    print(f"Tasks processed: {len(task_files)}")

    summarize_results()



if __name__ == "__main__":
    # Example: run on first 20 tasks in training set to test speed
    # run_experiment_on_dataset(dataset_dir="ARC-AGI-2/data/training", limit=20, visualize=True)
    run_experiment_on_dataset(dataset_dir="ARC-AGI-2/data/training", limit=20)

