import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch

# ── 1. Define the Problem ─────────────────────────────────────
# Regions of Australia (simplified to 5 main areas)
REGIONS = ["WA", "NT", "SA", "QLD", "NSW", "VIC"]

# Adjacency list – which regions share a border
NEIGHBOURS = {
    "WA":  ["NT", "SA"],
    "NT":  ["WA", "SA", "QLD"],
    "SA":  ["WA", "NT", "QLD", "NSW", "VIC"],
    "QLD": ["NT", "SA", "NSW"],
    "NSW": ["SA", "QLD", "VIC"],
    "VIC": ["SA", "NSW"],
}

COLOURS = ["Blue", "Red", "Green"]

# ── 2. Constraint Function ────────────────────────────────────
def is_consistent(region, colour, assignment):
    """
    Returns True if assigning colour to region does not
    violate any constraint (adjacent regions must differ in colour).
    """
    for neighbour in NEIGHBOURS[region]:
        if neighbour in assignment and assignment[neighbour] == colour:
            return False   # conflict found
    return True            # no conflict – safe to assign

# ── 3. Backtracking Search ────────────────────────────────────
def backtrack(assignment, regions):
    """
    Recursive backtracking algorithm.
    Returns a complete, consistent assignment or None if unsolvable.
    """
    # Base case: all regions have been assigned
    if len(assignment) == len(regions):
        return assignment

    # Select the next unassigned region (simple order)
    unassigned = [r for r in regions if r not in assignment]
    region = unassigned[0]

    for colour in COLOURS:
        if is_consistent(region, colour, assignment):
            assignment[region] = colour            # tentative assignment
            result = backtrack(assignment, regions)
            if result is not None:
                return result                      # solution found – propagate up
            del assignment[region]                 # undo (backtrack)

    return None   # no colour worked → trigger backtrack in parent call

# ── 4. Solve ──────────────────────────────────────────────────
print("=" * 50)
print("  Australia Map Colouring – CSP Backtracking")
print("=" * 50)

solution = backtrack({}, REGIONS)

if solution:
    print("\nSolution found!\n")
    for region, colour in solution.items():
        print(f"  {region:>4}  →  {colour}")
    print()

    # Verify all constraints are satisfied
    violations = 0
    for region, neighbours in NEIGHBOURS.items():
        for nb in neighbours:
            if solution[region] == solution[nb]:
                print(f"  ✗ Conflict: {region} and {nb} both assigned {solution[region]}")
                violations += 1
    if violations == 0:
        print("  ✓ All adjacency constraints satisfied.\n")
else:
    print("No solution found.")

# ── 5. Visualise the Solution ─────────────────────────────────
# Approximate polygon coordinates for each region (x, y of centre)
COORDS = {
    "WA":  (1.5, 4.0),
    "NT":  (4.0, 5.5),
    "SA":  (4.5, 3.0),
    "QLD": (6.5, 5.5),
    "NSW": (6.5, 3.0),
    "VIC": (5.8, 1.5),
}

COLOUR_MAP = {
    "Blue":  "#4A90D9",
    "Red":   "#E05C5C",
    "Green": "#5CB85C",
}

fig, ax = plt.subplots(figsize=(10, 7))
ax.set_xlim(0, 9)
ax.set_ylim(0, 8)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Australia Map Colouring – CSP Solution\n"
             "(No two adjacent regions share the same colour)",
             fontsize=13, fontweight="bold", pad=15)

# Draw edges (adjacency lines) first so nodes appear on top
drawn_edges = set()
for region, neighbours in NEIGHBOURS.items():
    for nb in neighbours:
        edge = tuple(sorted([region, nb]))
        if edge not in drawn_edges:
            x1, y1 = COORDS[region]
            x2, y2 = COORDS[nb]
            ax.plot([x1, x2], [y1, y2], color="#aaaaaa", lw=1.5, zorder=1)
            drawn_edges.add(edge)

# Draw nodes (regions)
NODE_RADIUS = 0.7
for region, (cx, cy) in COORDS.items():
    colour_name = solution[region]
    circle = plt.Circle((cx, cy), NODE_RADIUS,
                         color=COLOUR_MAP[colour_name],
                         ec="white", lw=2, zorder=2)
    ax.add_patch(circle)
    ax.text(cx, cy + 0.05, region, ha="center", va="center",
            fontsize=12, fontweight="bold", color="white", zorder=3)
    ax.text(cx, cy - 0.28, colour_name, ha="center", va="center",
            fontsize=8, color="white", zorder=3)

# Legend
legend_patches = [
    mpatches.Patch(color=COLOUR_MAP[c], label=c) for c in COLOURS
]
ax.legend(handles=legend_patches, loc="lower left",
          fontsize=11, title="Colours", title_fontsize=11,
          framealpha=0.9)

plt.tight_layout()
plt.savefig("australia_colouring.png", dpi=150, bbox_inches="tight")
plt.show()
print("Map saved → australia_colouring.png")