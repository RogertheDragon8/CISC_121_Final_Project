---
title: CISC 121 Final Project
sdk: gradio
colorFrom: green
colorTo: blue
short_description: 'Move-In Packing Priority App using Merge-Sort '
---

# CISC121_final_project

## Chosen Problem: Move-In Packing Priority
I chose the Move-In Packing Priority problem as it seemed like it would be an interesting problem to solve, and it also made me think about what priority I would assign to different items. I also figured that it would be cool to design an app that I could potentially see myself using.

## Chosen Algorithm: Merge Sort
I chose merge sort because for one I wanted a stable algorithm so that when the priority score of multiple items is the same, they would stay in the order they originally appeared. Merge sort also has consistent O(n log n) complexity regardless of best or worst case, whereas quick sort's time complexity will vary on a case-by-case basis.

## Demo Screenshot of the Visualization of a Fully Sorted List
Screenshot:
![Sorted List Visualization](MergeSortVisualizationIterations/MergeSortVisualizationIteration11.png)

## Problem Breakdown
Flowchart:
![Final Project Flowchart](Flowchart/Final%20Project%20Flowchart_page001.png)


## Pillars of Computational Thinking
### Decomposition
 - Representing items
 - Picking priority
 - Calculating priority score
 - Sorting items
 - Displaying outputs
 - Visualizing movement
### Pattern Recognition
 - Certain items share the same attributes
 - Priority score is computed the same way for every item
 - Sorting is a repeated operation
 - Visualization will always be in predictable patterns
### Abstraction
 - A good physics simulation is not necessary for the moving boxes
 - Multiple attributes are reduced into a single priority score
 - Each item can be treated as a simple object rather than a 3D box
### Algorithm Design
 - Designing the formula for priority score
 - Implementing the sorting algorithm
 - Coding the animation for the visualizing steps

## Steps to Run (local) + requirements.txt
To run locally first download the zip for the project from GitHub. Next you need to install the required packages, which will require you to open a terminal, then navigate to the project folder, for example: cd Downloads/CISC121_final_project . Once you have made it to the project folder, run the following command: pip install -r requirements.txt which will install all the required packages. Then you can finally run the app with the command: python CISC_121_Final_Project.py


## How to Use the App
### Adding Items:
 - Click “Add Item Row” to insert a new row into the table.
 - Fill in each item’s:
    - Label
    - Weight (> 0 and ≤ 1000)
    - Fragility (> 0 and ≤ 1000)
    - Priority (> 0 and ≤ 1000)


### Input Validation  
The app will show an error if:
 - Any field is empty
 - Weight, fragility, or priority are zero or negative
 - Any numeric value exceeds 1000
 - A non‑numeric value is entered in a numeric column

### Run the Visualization
 - Click “Run Merge Sort Visualization”
 - The app computes priority scores, performs merge sort, and displays each step as an animation.

### Understanding the Visualization
 - Blue bars = items not yet placed in sorted order
 - Green bars = items that have been placed
 - The current iteration
 - A description of what merge sort is doing
 - A bar chart of priority scores


## Hugging Face Space Link:
https://huggingface.co/spaces/Sebmcbeath/CISC_121_Final_Project


## Testing & Verification
To ensure the app works correctly, the following tests were performed:

### Functionality Tests

 - Verified that merge sort correctly orders items by computed priority score
 - Confirmed that the visualization updates at each merge step
 - Ensured the UI responds correctly to user input


### Edge Case Tests

 - Empty rows are correctly rejected
 - Missing fields cause an error message to be displayed
 - Zero values are rejected as invalid
 - Negative values are rejected
 - Extremely large values (>1000) are rejected
 - Non‑numeric input in numeric fields are rejected
 - Single‑item list lets visualization still run
 - With multiple items with identical priority scores stable ordering is preserved

Proof of all edge case tests can be viewed in the Testing folder in the Hugging Face space, or through this link:
[View edge case tests](Testing/)

## Author & Acknowledgments
### Author:  
### Sebastian McBeath (CISC 121, Queen’s University)

### Acknowledgments:

Gradio documentation for UI components

Matplotlib documentation for visualization techniques

Standard merge sort algorithm references from course materials

AI assistance was used for debugging and UI improvements

No copyrighted code or external datasets were used.