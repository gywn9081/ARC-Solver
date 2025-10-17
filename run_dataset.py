# run_dataset.py
from arc_loader import load_arc_task, load_dataset
from solver import solve_csp  # assume your solver has this entrypoint
import numpy as np

def evaluate_solver(dataset_dir):
    total, correct = 0, 0

    for task_path in load_dataset(dataset_dir):
        csp, inp, expected = load_arc_task(task_path)
        solution = solve_csp(csp, inp)

        total += 1
        if np.array_equal(solution, expected):
            correct += 1
        print(f"{task_path}: {'✔' if np.array_equal(solution, expected) else '✘'}")

    accuracy = correct / total if total else 0
    print(f"\nAccuracy on {dataset_dir}: {accuracy:.2%}")

if __name__ == "__main__":
    evaluate_solver("./ARC-AGI-2/data/training")  # or data/evaluation
