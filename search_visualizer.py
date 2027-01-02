import tkinter as tk
from tkinter import ttk
from pprint import pprint
from collections import Counter
from copy import deepcopy

from solvers.backtracking import solve_backtracking
from solvers.branch_bound import solve_branch_and_bound


def capture_search_events(board, algorithm):
    events = []

    def record_event(event):
        events.append(deepcopy(event))

    if algorithm == "backtracking":
        result = solve_backtracking(
            board,
            max_depth=5,
            max_nodes=100000,
            on_event=record_event
        )

    elif algorithm == "branch_bound":
        result = solve_branch_and_bound(
            board,
            max_nodes=100000,
            on_event=record_event
        )

    else:
        raise ValueError("Unknown algorithm")

    return result, events
EVENT_COLORS = {
    "explore": "#2563eb",
    "bound": "#7c3aed",
    "backtrack": "#ea580c",
    "prune": "#dc2626",
    "best_update": "#0891b2",
    "goal": "#16a34a"
}

EVENT_DESCRIPTIONS = {
    "explore": "Exploring a puzzle state",
    "bound": "Evaluating search bound",
    "backtrack": "Backtracking to a previous search level",
    "prune": "Pruning a search branch",
    "best_update": "Best solution updated",
    "goal": "Goal state reached"
}
def display_search_board(board_frame, board, event_type="explore"):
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

                tile_color = EVENT_COLORS.get(
                    event_type,
                    "#2563eb"
                )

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
def show_search_visualization(parent, board, algorithm):
    result, events = capture_search_events(
        board, algorithm
    )

    search_window = tk.Toplevel(parent)

    search_window.title("Search Process Visualization")
    search_window.geometry("1000x750")
    search_window.configure(bg="#f0f4f8")

    heading = tk.Label(
        search_window,
        text="Search Process Visualization",
        font=("Arial", 24, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    heading.pack(pady=20)

    algorithm_name = (
        "Backtracking"
        if algorithm == "backtracking"
        else "Branch and Bound"
    )

    algorithm_label = tk.Label(
        search_window,
        text=f"Algorithm: {algorithm_name}",
        font=("Arial", 16, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    algorithm_label.pack(pady=10)

    event_label = tk.Label(
        search_window,
        text=f"Total captured events: {len(events)}",
        font=("Arial", 14),
        bg="#f0f4f8",
        fg="#15803d"
    )

    event_label.pack(pady=10)
    content_frame = tk.Frame(
        search_window,
        bg="#f0f4f8"
    )

    content_frame.pack(pady=15)

    board_frame = tk.Frame(
        content_frame,
        bg="#cbd5e1"
    )

    board_frame.pack(
        side="left",
        padx=20
    )

    info_frame = tk.Frame(
        content_frame,
        bg="#f0f4f8"
    )

    info_frame.pack(
        side="left",
        padx=20
    )
    info_heading = tk.Label(
        info_frame,
        text="Search Information",
        font=("Arial", 18, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    info_heading.pack(pady=10)

    info_table = ttk.Treeview(
        info_frame,
        columns=("metric", "value"),
        show="headings",
        height=10
    )

    info_table.heading("metric", text="Metric")
    info_table.heading("value", text="Value")

    info_table.column(
        "metric",
        width=180,
        anchor="w"
    )

    info_table.column(
        "value",
        width=160,
        anchor="center"
    )

    info_table.pack(pady=10)
    current_event = 0
    is_playing = False
    playback_job = None

    if events:
        display_search_board(
            board_frame,
            events[current_event]["state"],
            events[current_event]["type"]
        )
    else:
        display_search_board(board_frame, board)
    event_position_label = tk.Label(
        search_window,
        text=f"Event 1 / {len(events)}" if events else "No events captured",
        font=("Arial", 14, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    event_position_label.pack(pady=10)
    event_description_label = tk.Label(
        search_window,
        text="",
        font=("Arial", 14, "bold"),
        bg="#f0f4f8",
        fg="#1e3a5f"
    )

    event_description_label.pack(pady=5)
    def update_search_information(event):
        event_type = event.get("type", "unknown")
        event_description_label.config(
            text=EVENT_DESCRIPTIONS.get(
                event_type,
                f"Search event: {event_type}"
            ),
            fg=EVENT_COLORS.get(
                event_type,
                "#1e3a5f"
            )
        )
        for item in info_table.get_children():
            info_table.delete(item)

        stats = event.get("stats", {})

        metrics = [
            ("Event type", event.get("type")),
            ("Depth", event.get("depth")),
            ("Cost (g)", event.get("g")),
            ("Heuristic (h)", event.get("h")),
            ("Total cost (f)", event.get("f")),
            ("Nodes generated", stats.get("nodes_generated")),
            ("Nodes expanded", stats.get("nodes_expanded")),
            ("Nodes pruned", stats.get("nodes_pruned")),
            ("Backtracks", stats.get("backtracks")),
            ("Reason", event.get("reason"))
        ]

        for label, value in metrics:
            if value is None:
                value = "N/A"

            info_table.insert(
                "",
                "end",
                values=(label, value)
            )
    def show_current_event():
        if not events:
            return

        event = events[current_event]

        display_search_board(
            board_frame,
            event["state"],
            event["type"]
        )

        update_search_information(event)

        event_position_label.config(
            text=f"Event {current_event + 1} / {len(events)}"
        )

        previous_button.config(
            state="normal"
            if current_event > 0 and not is_playing
            else "disabled"
        )

        next_button.config(
            state="normal"
            if current_event < len(events) - 1 and not is_playing
            else "disabled"
        )

        play_button.config(
            state="normal"
            if current_event < len(events) - 1 and not is_playing
            else "disabled"
        )

        pause_button.config(
            state="normal" if is_playing else "disabled"
        )
    def previous_event():
        nonlocal current_event

        if current_event > 0:
            current_event -= 1

            show_current_event()


    def next_event():
        nonlocal current_event

        if current_event < len(events) - 1:
            current_event += 1

            show_current_event()
    def pause_search():
        nonlocal is_playing, playback_job

        is_playing = False

        if playback_job is not None:
            search_window.after_cancel(playback_job)
            playback_job = None

        show_current_event()


    def play_next_event():
        nonlocal current_event, playback_job

        playback_job = None

        if not is_playing:
            return

        if current_event < len(events) - 1:
            current_event += 1

            show_current_event()

        if current_event >= len(events) - 1:
            pause_search()
        else:
            playback_job = search_window.after(
                500,
                play_next_event
            )


    def play_search():
        nonlocal is_playing, playback_job

        if not events or is_playing:
            return

        if current_event >= len(events) - 1:
            return

        is_playing = True

        show_current_event()

        playback_job = search_window.after(
            500,
            play_next_event
        )
    controls_frame = tk.Frame(
        search_window,
        bg="#f0f4f8"
    )

    controls_frame.pack(pady=10)

    previous_button = tk.Button(
        controls_frame,
        text="Previous",
        font=("Arial", 12, "bold"),
        bg="#475569",
        fg="white",
        width=10,
        command=previous_event,
        state="disabled"
    )

    previous_button.pack(side="left", padx=8)

    next_button = tk.Button(
        controls_frame,
        text="Next",
        font=("Arial", 12, "bold"),
        bg="#2563eb",
        fg="white",
        width=10,
        command=next_event,
        state="disabled"
    )

    next_button.pack(side="left", padx=8)

    play_button = tk.Button(
        controls_frame,
        text="Play",
        font=("Arial", 12, "bold"),
        bg="#16a34a",
        fg="white",
        width=10,
        command=play_search,
        state="disabled"
    )

    play_button.pack(side="left", padx=8)

    pause_button = tk.Button(
        controls_frame,
        text="Pause",
        font=("Arial", 12, "bold"),
        bg="#dc2626",
        fg="white",
        width=10,
        command=pause_search,
        state="disabled"
    )

    pause_button.pack(side="left", padx=8)
    if events:
        show_current_event()
    def close_search_window():
        pause_search()

        search_window.destroy()

    search_window.protocol(
        "WM_DELETE_WINDOW",
        close_search_window
    )
if __name__ == "__main__":
    root = tk.Tk()

    root.withdraw()

    board = (
        1, 2, 3, 4,
        5, 6, 7, 8,
        9, 10, 11, 12,
        13, 0, 14, 15
    )

    show_search_visualization(
        root,
        board,
        "branch_bound"
    )

    root.bind(
        "<Destroy>",
        lambda event: root.quit()
        if isinstance(event.widget, tk.Toplevel)
        else None
    )

    root.mainloop()