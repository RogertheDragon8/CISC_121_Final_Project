"""
CISC121 Final Project
Move-In Packing Priority App
Merge Sort Visualization Based On Priority Sorting
"""

from dataclasses import dataclass
import matplotlib.pyplot as plt
import gradio as gr
import tempfile


# Data Model

@dataclass
class BoxItem:
    label: str
    weight: float
    fragility: int
    priority: int


# Priority Score formula/calculation

def compute_priority_score(item: BoxItem) -> float:
    return item.priority * 3 + item.fragility * 2 + item.weight * 0.5


# Merge Sort

class MergeSortTracker:
    def __init__(self):
        self.iteration = 0

    def next_iteration(self):
        self.iteration += 1
        return self.iteration

def merge_sort(items, tracker, frame_callback=None):
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left = merge_sort(items[:mid], tracker, frame_callback)
    right = merge_sort(items[mid:], tracker, frame_callback)

    merged = merge(left, right, tracker, frame_callback)
    return merged

def merge(left, right, tracker, frame_callback):
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        iteration = tracker.next_iteration()

        if compute_priority_score(left[i]) >= compute_priority_score(right[j]):
            merged.append(left[i])
            current_item = left[i]
            i += 1
        else:
            merged.append(right[j])
            current_item = right[j]
            j += 1

        if frame_callback:
            frame_callback(
                merged + left[i:] + right[j:],
                len(merged),
                iteration,
                f"Iteration {iteration}: Comparing items to decide which should come first.\n"
                f"Currently placing: {current_item.label} "
                f"(Priority Score: {compute_priority_score(current_item):.2f})"
            )

    merged.extend(left[i:])
    merged.extend(right[j:])

    iteration = tracker.next_iteration()
    if frame_callback:
        frame_callback(
            merged,
            len(merged),
            iteration,
            f"Iteration {iteration}: Finished merging a small group of items into sorted order."
        )

    return merged


# Frame Rendering via Matplotlib

def render_frame(items, sorted_count, iteration, message):
    fig, ax = plt.subplots(figsize=(10, 5))

    scores = [compute_priority_score(i) for i in items]
    labels = [i.label for i in items]
    colors = ["green" if idx < sorted_count else "blue" for idx in range(len(items))]

    ax.bar(labels, scores, color=colors)
    ax.set_title(f"Merge Sort Visualization — Step {iteration}")
    ax.set_ylabel("Priority Score")
    ax.set_ylim(0, max(scores) * 1.2)

    ax.text(
        1.02, 0.5,
        f"{message}\n\nSorted items: {sorted_count}\nUnsorted items: {len(items) - sorted_count}",
        transform=ax.transAxes,
        fontsize=10,
        verticalalignment="center",
        bbox=dict(facecolor="white", alpha=0.8)
    )

    temp = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    plt.savefig(temp.name, bbox_inches="tight")
    plt.close(fig)
    return temp.name


# Input Validation which works now

def validate_inputs(data):
    
    if data is None:
        data = []
    elif hasattr(data, "values"):  
        data = data.values.tolist()

    # Remove completely empty rows
    data = [row for row in data if any(cell not in ("", None, "") for cell in row)]
    # All of the edge case checks
    if not data:
        return None, "❌ Please enter at least one item."

    

    items = []
    for row in data:
        if len(row) < 4:
            return None, "❌ Each row must have Label, Weight, Fragility, and Priority."

        if any(v in ("", None) for v in row):
            return None, "❌ All fields must be filled."

        label, weight, fragility, priority = row

        try:
            weight = float(weight)
            fragility = int(fragility)
            priority = int(priority)
        except ValueError:
            return None, "❌ Weight, fragility, and priority must be numeric."

        if weight < 0 or fragility < 0 or priority < 0:
            return None, "❌ Negative values are not allowed."

        if weight > 1000 or fragility > 1000 or priority > 1000:
            return None, "❌ Values above 1000 are unrealistic."

        if weight <= 0 or fragility <= 0 or priority <= 0:
            return None, "❌ Weight, fragility, and priority must all be greater than zero."
        
        items.append(BoxItem(label, weight, fragility, priority))

    return items, None


# Add Row Function 

def add_row(current_table):
    if current_table is None:
        current_table = []
    elif hasattr(current_table, "values"):  
        current_table = current_table.values.tolist()

    current_table.append(["", None, None, None])
    return current_table


# Visualization Logic

def run_visualization(data):
    items, error = validate_inputs(data)
    if error:
        return None, error

    frames = []
    tracker = MergeSortTracker()

    frames.append(
        render_frame(
            items,
            sorted_count=0,
            iteration=0,
            message="Initial List: Items are unsorted. The algorithm will now begin splitting the list."
        )
    )

    def frame_callback(items, sorted_count, iteration, message):
        frames.append(render_frame(items, sorted_count, iteration, message))

    merge_sort(items, tracker, frame_callback)

    return frames, "✅ Visualization complete!"


# Gradio UI Stuff

with gr.Blocks() as demo:
    gr.Markdown("# 📦 Move-In Packing Priority — Merge Sort Visualization")
    gr.Markdown("Enter your items below, then run the visualization to see how merge sort organizes them by priority.")

    input_table = gr.Dataframe(
        headers=["Label", "Weight", "Fragility", "Priority"],
        datatype=["str", "number", "number", "number"],
        interactive=True,
        label="Enter your packing items"
    )

    add_button = gr.Button("➕ Add Item Row")
    run_button = gr.Button("Run Merge Sort Visualization")

    gallery = gr.Gallery(label="Sorting Animation", show_label=True, columns=1, height=600)
    message_output = gr.Textbox(label="Status / Errors")

    add_button.click(add_row, inputs=input_table, outputs=input_table)
    run_button.click(run_visualization, inputs=input_table, outputs=[gallery, message_output])

demo.launch()
