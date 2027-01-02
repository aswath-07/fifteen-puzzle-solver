import tkinter as tk
from tkinter import simpledialog, messagebox, ttk
import puzzle
from main import generate_puzzle, run_solver
from benchmark import compare_algorithms
from search_visualizer import show_search_visualization
def display_board(board_frame, board):
    for widget in board_frame.winfo_children():
        widget.destroy()

    for row in range(4):
        for col in range(4):
            index = row * 4 + col
            tile = board[index]

            if tile == 0:
                tile_text = ""
                tile_color = "#e2e8f0"
            else:
                tile_text = str(tile)
                tile_color = "#2563eb"

            tile_label = tk.Label(
                board_frame,
                text=tile_text,
                font=("Arial", 20, "bold"),
                width=4,
                height=2,
                bg=tile_color,
                fg="white"
            )

            tile_label.grid(
                row=row,
                column=col,
                padx=4,
                pady=4
            )
def main():
    root = tk.Tk()

    root.title("Fifteen Puzzle Solver")
    root.geometry("900x800")
    root.state("zoomed")
    root.configure(bg="#f0f4f8")

    heading = tk.Label(
        root,
        text="Fifteen Puzzle Solver",
        font=("Arial", 24, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    heading.pack(pady=5)
    content_frame = tk.Frame(
        root,
        bg="#f0f4f8"
    )

    content_frame.pack(fill="both", expand=True)

    left_frame = tk.Frame(
        content_frame,
        bg="#f0f4f8"
    )

    left_frame.pack(
        side="left",
        fill="both",
        expand=True,
        padx=20
    )

    right_frame = tk.Frame(
        content_frame,
        bg="#f0f4f8"
    )

    right_frame.pack(
        side="right",
        fill="both",
        expand=True,
        padx=20
    )
    board_frame = tk.Frame(
        left_frame,
        bg="#cbd5e1"
    )

    board_frame.pack(pady=5)

    board = puzzle.goal_state()

    solution_result = None
    current_step = 0
    is_playing = False
    playback_job = None

    display_board(board_frame, board)
    def generate_random_board():
        nonlocal board, solution_result

        board = generate_puzzle(5)

        solution_result = None
        reset_navigation()
        clear_performance()
        display_board(board_frame, board)

        status_label.config(
            text="Ready to solve",
            fg="#1e3a5f"
        )
    generate_button = tk.Button(
            left_frame,
            text="Generate Random Puzzle",
            font=("Arial", 12, "bold"),
            bg="#16a34a",
            fg="white",
            padx=15,
            pady=5,
            cursor="hand2",
            command=generate_random_board
        )
    
    generate_button.pack(pady=10)
    def enter_manual_board():
        nonlocal board, solution_result
        pause_solution()
        user_input = simpledialog.askstring(
            "Enter Puzzle",
            "Enter 16 numbers separated by spaces.\n"
            "Use 0 to represent the empty tile.",
            parent=root
        )

        if user_input is None:
            return

        try:
            new_board = tuple(map(int, user_input.split()))

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter numbers only.",
                parent=root
            )
            return

        if not puzzle.validate_board(new_board):
            messagebox.showerror(
                "Invalid Board",
                "Enter numbers 0 to 15 exactly once.",
                parent=root
            )
            return

        if not puzzle.is_solvable(new_board):
            messagebox.showerror(
                "Unsolvable Puzzle",
                "This puzzle cannot be solved.",
                parent=root
            )
            return

        board = new_board

        solution_result = None

        reset_navigation()
        clear_performance()
        display_board(board_frame, board)

        status_label.config(
            text="Ready to solve",
            fg="#1e3a5f"
        )
    manual_button = tk.Button(
        left_frame,
        text="Enter Puzzle Manually",
        font=("Arial", 12, "bold"),
        bg="#7c3aed",
        fg="white",
        padx=15,
        pady=5,
        cursor="hand2",
        command=enter_manual_board
    )

    manual_button.pack(pady=10)
    algorithm_label = tk.Label(
        left_frame,
        text="Select Algorithm",
        font=("Arial", 14, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    algorithm_label.pack(pady=5)
    selected_algorithm = tk.StringVar(
        value="Backtracking"
    )
    algorithm_dropdown = ttk.Combobox(
        left_frame,
        textvariable=selected_algorithm,
        values=["Backtracking", "Branch and Bound"],
        state="readonly",
        font=("Arial", 12),
        width=25
    )

    algorithm_dropdown.pack(pady=5)
    def solve_current_board():
        nonlocal solution_result, current_step

        solution_result = None

        reset_navigation()

        algorithm_name = selected_algorithm.get()

        if algorithm_name == "Backtracking":
            algorithm = "backtracking"
        else:
            algorithm = "branch_bound"

        status_label.config(
            text="Solving puzzle...",
            fg="#ea580c"
        )

        root.update_idletasks()

        solution_result = run_solver(board, algorithm)
        display_performance(
            solution_result,
            algorithm_name
        )
        if solution_result["solved"]:
            total_moves = solution_result["solution_cost"]

            status_label.config(
                text=f"Solution found! Total moves: {total_moves}",
                fg="#15803d"
            )

            current_step = 0

            show_current_step()

        else:
            status_label.config(
                text="Solution not found!",
                fg="#dc2626"
            )

            display_board(board_frame, board)

            messagebox.showwarning(
                "Solver Status",
                solution_result["message"],
                parent=root
            )
    solve_button = tk.Button(
        left_frame,
        text="Solve Puzzle",
        font=("Arial", 14, "bold"),
        bg="#ea580c",
        fg="white",
        padx=20,
        pady=5,
        cursor="hand2",
        command=solve_current_board
    )

    solve_button.pack(pady=10)
    status_label = tk.Label(
        left_frame,
        text="Ready to solve",
        font=("Arial", 12, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f",
        wraplength=700
    )

    status_label.pack(pady=5)
    def show_current_step():
        if solution_result is None:
            return

        if not solution_result["solved"]:
            return

        path = solution_result["path"]
        moves = solution_result["moves"]

        display_board(board_frame, path[current_step])

        step_label.config(
            text=f"Step {current_step} / {len(path) - 1}"
        )

        if current_step == 0:
            move_label.config(text="Initial board")
        else:
            move_label.config(
                text=f"Moved tile: {moves[current_step - 1]}"
            )

        update_navigation_buttons()
    def previous_step():
        nonlocal current_step

        if solution_result is None or not solution_result["solved"]:
            return

        if current_step > 0:
            current_step -= 1

            show_current_step()


    def next_step():
        nonlocal current_step

        if solution_result is None or not solution_result["solved"]:
            return

        if current_step < len(solution_result["path"]) - 1:
            current_step += 1

            show_current_step()
    step_label = tk.Label(
        left_frame,
        text="Step: --",
        font=("Arial", 12, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    step_label.pack(pady=2)

    move_label = tk.Label(
        left_frame,
        text="",
        font=("Arial", 11),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    move_label.pack(pady=2)

    navigation_frame = tk.Frame(
        left_frame,
        bg="#f0f4f8"
    )

    navigation_frame.pack(pady=5)

    previous_button = tk.Button(
        navigation_frame,
        text="Previous",
        font=("Arial", 12, "bold"),
        bg="#475569",
        fg="white",
        width=10,
        command=previous_step,
        state="disabled"
    )

    previous_button.grid(row=0, column=0, padx=10)

    next_button = tk.Button(
        navigation_frame,
        text="Next",
        font=("Arial", 12, "bold"),
        bg="#2563eb",
        fg="white",
        width=10,
        command=next_step,
        state="disabled"
    )

    next_button.grid(row=0, column=1, padx=10)
    def pause_solution():
        nonlocal is_playing, playback_job

        is_playing = False

        if playback_job is not None:
            root.after_cancel(playback_job)
            playback_job = None

        update_navigation_buttons()
    def auto_play_step():
        nonlocal current_step, playback_job

        playback_job = None

        if not is_playing:
            return

        if solution_result is None or not solution_result["solved"]:
            pause_solution()
            return

        if current_step < len(solution_result["path"]) - 1:
            current_step += 1

            show_current_step()

        if current_step < len(solution_result["path"]) - 1:
            playback_job = root.after(800, auto_play_step)
        else:
            pause_solution()
    def play_solution():
        nonlocal is_playing, playback_job

        if solution_result is None or not solution_result["solved"]:
            return

        if is_playing:
            return

        if current_step >= len(solution_result["path"]) - 1:
            return

        is_playing = True

        update_navigation_buttons()

        playback_job = root.after(800, auto_play_step)
    play_button = tk.Button(
        navigation_frame,
        text="Play",
        font=("Arial", 12, "bold"),
        bg="#16a34a",
        fg="white",
        width=10,
        command=play_solution,
        state="disabled"
    )

    play_button.grid(row=0, column=2, padx=10)

    pause_button = tk.Button(
        navigation_frame,
        text="Pause",
        font=("Arial", 12, "bold"),
        bg="#dc2626",
        fg="white",
        width=10,
        command=pause_solution,
        state="disabled"
    )

    pause_button.grid(row=0, column=3, padx=10)
    def reset_navigation():
        nonlocal current_step

        pause_solution()

        current_step = 0

        step_label.config(text="Step: --")
        move_label.config(text="")

        update_navigation_buttons()
    def update_navigation_buttons():
        has_solution = (
            solution_result is not None
            and solution_result["solved"]
        )

        can_go_back = has_solution and current_step > 0

        can_go_next = (
            has_solution
            and current_step < len(solution_result["path"]) - 1
        )

        previous_button.config(
            state="normal"
            if can_go_back and not is_playing
            else "disabled"
        )

        next_button.config(
            state="normal"
            if can_go_next and not is_playing
            else "disabled"
        )

        play_button.config(
            state="normal"
            if can_go_next and not is_playing
            else "disabled"
        )

        pause_button.config(
            state="normal"
            if is_playing
            else "disabled"
        )
    performance_heading = tk.Label(
        right_frame,
        text="Performance Metrics",
        font=("Arial", 20, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    performance_heading.pack(pady=10)
    performance_table = ttk.Treeview(
        right_frame,
        columns=("metric", "value"),
        show="headings",
        height=12
    )

    performance_table.heading(
        "metric",
        text="Metric"
    )

    performance_table.heading(
        "value",
        text="Value"
    )

    performance_table.column(
        "metric",
        width=180,
        anchor="w"
    )

    performance_table.column(
        "value",
        width=180,
        anchor="center"
    )

    performance_table.pack(
        fill="x",
        pady=10
    )
    def display_performance(result, algorithm_name):
        for item in performance_table.get_children():
            performance_table.delete(item)

        metrics = [
            ("Algorithm", algorithm_name),
            ("Solved", result["solved"]),
            ("Solution cost", result["solution_cost"]),
            ("Nodes generated", result["nodes_generated"]),
            ("Nodes expanded", result["nodes_expanded"]),
            ("Nodes pruned", result["nodes_pruned"]),
            ("Backtracks", result["backtracks"]),
            (
                "Execution time (seconds)",
                f"{result['execution_time']:.6f}"
            ),
            (
                "Execution time (ms)",
                f"{result['execution_time'] * 1000:.4f}"
            ),
            ("Optimality certified", result["optimal"]),
            ("Status", result["message"])
        ]

        for metric, value in metrics:
            performance_table.insert(
                "",
                "end",
                values=(metric, value)
            )
    def clear_performance():
        for item in performance_table.get_children():
            performance_table.delete(item)
    def show_comparison():
        pause_solution()

        results = compare_algorithms(board)

        bt = results["backtracking"]
        bb = results["branch_bound"]

        comparison_window = tk.Toplevel(root)

        comparison_window.title("Algorithm Comparison")
        comparison_window.geometry("1000x800")
        comparison_window.state("zoomed")
        comparison_window.configure(bg="#f0f4f8")

        comparison_heading = tk.Label(
            comparison_window,
            text="Algorithm Performance Comparison",
            font=("Arial", 20, "bold"),
            bg="#f0f4f8",
            fg="#1e3a5f"
        )

        comparison_heading.pack(pady=15)
        comparison_table = ttk.Treeview(
            comparison_window,
            columns=("metric", "backtracking", "branch_bound"),
            show="headings",
            height=10
        )

        comparison_table.heading(
            "metric",
            text="Metric"
        )

        comparison_table.heading(
            "backtracking",
            text="Backtracking"
        )

        comparison_table.heading(
            "branch_bound",
            text="Branch and Bound"
        )

        comparison_table.column(
            "metric",
            width=250,
            anchor="w"
        )

        comparison_table.column(
            "backtracking",
            width=250,
            anchor="center"
        )

        comparison_table.column(
            "branch_bound",
            width=250,
            anchor="center"
        )

        comparison_table.pack(
            fill="x",
            padx=20,
            pady=10
        )
        metrics = [
            ("Solved", "solved"),
            ("Solution cost", "solution_cost"),
            ("Nodes generated", "nodes_generated"),
            ("Nodes expanded", "nodes_expanded"),
            ("Nodes pruned", "nodes_pruned"),
            ("Backtracks", "backtracks"),
            ("Optimality certified", "optimal"),
            ("Status", "message")
        ]

        for label, key in metrics:
            comparison_table.insert(
                "",
                "end",
                values=(label, bt[key], bb[key])
            )

        comparison_table.insert(
            "",
            "end",
            values=(
                "Execution time (seconds)",
                f"{bt['execution_time']:.6f}",
                f"{bb['execution_time']:.6f}"
            )
        )

        comparison_table.insert(
            "",
            "end",
            values=(
                "Execution time (ms)",
                f"{bt['execution_time'] * 1000:.4f}",
                f"{bb['execution_time'] * 1000:.4f}"
            )
        )
        charts_frame = tk.Frame(
            comparison_window,
            bg="#f0f4f8"
        )

        charts_frame.pack(fill="x", padx=10, pady=5)

        time_frame = tk.Frame(
            charts_frame,
            bg="#f0f4f8"
        )

        time_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        nodes_frame = tk.Frame(
            charts_frame,
            bg="#f0f4f8"
        )

        nodes_frame.pack(
            side="right",
            fill="both",
            expand=True
        )
        chart_heading = tk.Label(
            time_frame,
            text="Execution Time Comparison",
            font=("Arial", 16, "bold"),
            bg="#f0f4f8",
            fg="#1e3a5f"
        )
        chart_heading.pack(pady=5)
        time_canvas = tk.Canvas(
            time_frame,
            width=650,
            height=250,
            bg="white",
            highlightthickness=1,
            highlightbackground="#cbd5e1"
        )

        time_canvas.pack(pady=5)
        bt_time = bt["execution_time"] * 1000
        bb_time = bb["execution_time"] * 1000

        max_time = max(bt_time, bb_time, 0.000001)

        chart_height = 150
        baseline = 200

        bt_height = (bt_time / max_time) * chart_height
        bb_height = (bb_time / max_time) * chart_height
        time_canvas.create_line(
            70, 30, 70, baseline,
            width=2
        )

        time_canvas.create_line(
            70, baseline, 600, baseline,
            width=2
        )

        time_canvas.create_text(
            20, 110,
            text="Time (ms)",
            angle=90,
            font=("Arial", 10, "bold")
        )

        for i in range(6):
            y = baseline - (i / 5) * chart_height
            value = (i / 5) * max_time

            time_canvas.create_line(
                70, y, 600, y,
                fill="#e2e8f0"
            )

            time_canvas.create_text(
                62, y,
                text=f"{value:.4f}",
                anchor="e",
                font=("Arial", 8)
            )
        time_canvas.create_rectangle(
            150,
            baseline - bt_height,
            270,
            baseline,
            fill="#2563eb",
            outline=""
        )

        time_canvas.create_text(
            210,
            baseline - bt_height - 12,
            text=f"{bt_time:.4f} ms",
            font=("Arial", 11, "bold")
        )

        time_canvas.create_text(
            210,
            baseline + 20,
            text="Backtracking",
            font=("Arial", 11, "bold")
        )
        time_canvas.create_rectangle(
            380,
            baseline - bb_height,
            500,
            baseline,
            fill="#16a34a",
            outline=""
        )

        time_canvas.create_text(
            440,
            baseline - bb_height - 12,
            text=f"{bb_time:.4f} ms",
            font=("Arial", 11, "bold")
        )

        time_canvas.create_text(
            440,
            baseline + 20,
            text="Branch and Bound",
            font=("Arial", 11, "bold")
        )
        nodes_heading = tk.Label(
            nodes_frame,
            text="Search Nodes Comparison",
            font=("Arial", 16, "bold"),
            bg="#f0f4f8",
            fg="#1e3a5f"
        )

        nodes_heading.pack(pady=5)

        nodes_canvas = tk.Canvas(
            nodes_frame,
            width=500,
            height=250,
            bg="white",
            highlightthickness=1,
            highlightbackground="#cbd5e1"
        )

        nodes_canvas.pack(pady=5)
        bt_generated = bt["nodes_generated"]
        bb_generated = bb["nodes_generated"]

        bt_expanded = bt["nodes_expanded"]
        bb_expanded = bb["nodes_expanded"]

        max_nodes = max(
            bt_generated,
            bb_generated,
            bt_expanded,
            bb_expanded,
            1
        )

        nodes_baseline = 190
        nodes_chart_height = 140
        nodes_canvas.create_line(
            60, 30, 60, nodes_baseline,
            width=2
        )

        nodes_canvas.create_line(
            60, nodes_baseline, 470, nodes_baseline,
            width=2
        )

        for i in range(6):
            y = nodes_baseline - (i / 5) * nodes_chart_height
            value = (i / 5) * max_nodes

            nodes_canvas.create_line(
                60, y, 470, y,
                fill="#e2e8f0"
            )

            nodes_canvas.create_text(
                50, y,
                text=f"{value:.1f}",
                anchor="e",
                font=("Arial", 9)
            )
        bars = [
            (110, bt_generated, "#2563eb"),
            (170, bb_generated, "#16a34a"),
            (310, bt_expanded, "#2563eb"),
            (370, bb_expanded, "#16a34a")
        ]

        for x, value, color in bars:
            bar_height = (
                value / max_nodes
            ) * nodes_chart_height

            nodes_canvas.create_rectangle(
                x,
                nodes_baseline - bar_height,
                x + 45,
                nodes_baseline,
                fill=color,
                outline=""
            )

            nodes_canvas.create_text(
                x + 22,
                nodes_baseline - bar_height - 12,
                text=str(value),
                font=("Arial", 10, "bold")
            )
        nodes_canvas.create_text(
            162, 210,
            text="Nodes Generated",
            font=("Arial", 10, "bold")
        )

        nodes_canvas.create_text(
            362, 210,
            text="Nodes Expanded",
            font=("Arial", 10, "bold")
        )

        nodes_canvas.create_rectangle(
            90, 230, 105, 242,
            fill="#2563eb",
            outline=""
        )

        nodes_canvas.create_text(
            112, 236,
            text="Backtracking",
            anchor="w",
            font=("Arial", 10)
        )

        nodes_canvas.create_rectangle(
            270, 230, 285, 242,
            fill="#16a34a",
            outline=""
        )

        nodes_canvas.create_text(
            292, 236,
            text="Branch and Bound",
            anchor="w",
            font=("Arial", 10)
        )
        if bt["execution_time"] < bb["execution_time"]:
            faster = "Backtracking"
        elif bb["execution_time"] < bt["execution_time"]:
            faster = "Branch and Bound"
        else:
            faster = "Both equal"

        if bt["nodes_generated"] < bb["nodes_generated"]:
            fewer_nodes = "Backtracking"
        elif bb["nodes_generated"] < bt["nodes_generated"]:
            fewer_nodes = "Branch and Bound"
        else:
            fewer_nodes = "Both equal"

        if bt["solved"] and bb["solved"]:
            if bt["solution_cost"] < bb["solution_cost"]:
                cost_summary = "Backtracking has lower cost"
            elif bb["solution_cost"] < bt["solution_cost"]:
                cost_summary = "Branch and Bound has lower cost"
            else:
                cost_summary = (
                    f"Both equal ({bt['solution_cost']} moves)"
                )
        else:
            cost_summary = "Both algorithms must solve the puzzle"

        bt_optimal = (
            "Certified" if bt["optimal"]
            else "Not certified"
        )

        bb_optimal = (
            "Certified" if bb["optimal"]
            else "Not certified"
        )

        if not (bt["solved"] and bb["solved"]):
            faster = "Not directly comparable"
            fewer_nodes = "Not directly comparable"
        def show_analysis():
            messagebox.showinfo(
                "Performance Analysis Summary",
                f"Faster algorithm: {faster}\n\n"
                f"Fewer nodes generated: {fewer_nodes}\n\n"
                f"Solution cost: {cost_summary}\n\n"
                f"Backtracking optimality: {bt_optimal}\n\n"
                f"Branch and Bound optimality: {bb_optimal}\n\n"
                "Analysis based on the current run only.",
                parent=comparison_window
            )
        analysis_button = tk.Button(
            comparison_window,
            text="View Performance Analysis",
            font=("Arial", 12, "bold"),
            bg="#0891b2",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2",
            command=show_analysis
        )

        analysis_button.pack(pady=5)
        close_button = tk.Button(
            comparison_window,
            text="Close Comparison",
            font=("Arial", 12, "bold"),
            bg="#475569",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2",
            command=comparison_window.destroy
        )

        close_button.pack(pady=10)
    compare_button = tk.Button(
        right_frame,
        text="Compare Algorithms",
        font=("Arial", 14, "bold"),
        bg="#0891b2",
        fg="white",
        padx=20,
        pady=10,
        cursor="hand2",
        command=show_comparison
    )

    compare_button.pack(pady=15)
    def visualize_search():
        pause_solution()

        algorithm_name = selected_algorithm.get()

        if algorithm_name == "Backtracking":
            algorithm = "backtracking"
        else:
            algorithm = "branch_bound"

        show_search_visualization(
            root,
            board,
            algorithm
        )
    visualize_button = tk.Button(
        right_frame,
        text="Visualize Search Process",
        font=("Arial", 14, "bold"),
        bg="#7c3aed",
        fg="white",
        padx=20,
        pady=10,
        cursor="hand2",
        command=visualize_search
    )

    visualize_button.pack(pady=10)
    root.mainloop()


if __name__ == "__main__":
    main()