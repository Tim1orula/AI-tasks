import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.cm as cm
import numpy as np
# ── 1. Nairobi Sub-Counties
SUB_COUNTIES = [
    "Westlands",      "Dagoretti North", "Dagoretti South",
    "Langata",        "Kibra",           "Roysambu",
    "Kasarani",       "Ruaraka",         "Embakasi South",
    "Embakasi North", "Embakasi Central","Embakasi East",
    "Embakasi West",  "Makadara",        "Kamukunji",
    "Starehe",        "Mathare",
]

# Adjacency based on shared borders (real Nairobi geography)
NEIGHBOURS = {
    "Westlands":        ["Dagoretti North", "Roysambu", "Starehe", "Kibra"],
    "Dagoretti North":  ["Westlands", "Dagoretti South", "Kibra"],
    "Dagoretti South":  ["Dagoretti North", "Kibra", "Langata"],
    "Langata":          ["Dagoretti South", "Kibra", "Embakasi West"],
    "Kibra":            ["Westlands", "Dagoretti North", "Dagoretti South",
                         "Langata", "Starehe", "Makadara"],
    "Roysambu":         ["Westlands", "Kasarani", "Starehe"],
    "Kasarani":         ["Roysambu", "Ruaraka", "Mathare", "Embakasi North"],
    "Ruaraka":          ["Kasarani", "Mathare", "Embakasi North", "Embakasi Central"],
    "Embakasi South":   ["Embakasi Central", "Embakasi East", "Embakasi West", "Makadara"],
    "Embakasi North":   ["Kasarani", "Ruaraka", "Embakasi Central", "Embakasi East"],
    "Embakasi Central": ["Ruaraka", "Embakasi North", "Embakasi East",
                         "Embakasi South", "Makadara"],
    "Embakasi East":    ["Embakasi North", "Embakasi Central", "Embakasi South"],
    "Embakasi West":    ["Langata", "Embakasi South", "Makadara"],
    "Makadara":         ["Kibra", "Kamukunji", "Starehe", "Embakasi Central",
                         "Embakasi South", "Embakasi West"],
    "Kamukunji":        ["Starehe", "Makadara", "Mathare"],
    "Starehe":          ["Westlands", "Roysambu", "Kibra", "Makadara",
                         "Kamukunji", "Mathare"],
    "Mathare":          ["Kasarani", "Ruaraka", "Kamukunji", "Starehe"],
}

# ── 2. Determine Minimum Colours Needed (Greedy + Backtrack) ─
def is_consistent(node, colour, assignment):
    """Check that colour does not conflict with any assigned neighbour."""
    for nb in NEIGHBOURS.get(node, []):
        if nb in assignment and assignment[nb] == colour:
            return False
    return True

def backtrack_with_k_colours(assignment, nodes, k):
    """Try to colour the graph using exactly k colours."""
    colours = list(range(k))
    if len(assignment) == len(nodes):
        return assignment
    unassigned = [n for n in nodes if n not in assignment]
    node = unassigned[0]
    for c in colours:
        if is_consistent(node, c, assignment):
            assignment[node] = c
            result = backtrack_with_k_colours(assignment, nodes, k)
            if result is not None:
                return result
            del assignment[node]
    return None

# Iterate k from 1 upward until a solution is found
print("=" * 55)
print("  Nairobi Sub-County Map Colouring – CSP Backtracking")
print("=" * 55)

min_colours = None
solution = None
for k in range(1, len(SUB_COUNTIES) + 1):
    result = backtrack_with_k_colours({}, SUB_COUNTIES, k)
    if result is not None:
        min_colours = k
        solution = result
        break

print(f"\nMinimum colours needed : {min_colours}")
print("\nSolution:")
for sc, c in solution.items():
    print(f"  {sc:<22} → Colour {c + 1}")

# Verify
violations = 0
for node, nbs in NEIGHBOURS.items():
    for nb in nbs:
        if solution[node] == solution[nb]:
            print(f"  ✗ Conflict: {node} ↔️ {nb}")
            violations += 1
if violations == 0:
    print("\n  ✓ All adjacency constraints satisfied.")

# ── 3. Visualise as a Graph ───────────────────────────────────
# Place nodes in a rough circular / clustered layout
np.random.seed(42)
angles = np.linspace(0, 2 * np.pi, len(SUB_COUNTIES), endpoint=False)
COORDS = {sc: (3.8 * np.cos(a), 3.8 * np.sin(a))
          for sc, a in zip(SUB_COUNTIES, angles)}

# Tweak a few positions for readability
COORDS.update({
    "Starehe":          (0.0,  0.5),
    "Kamukunji":        (1.2,  0.8),
    "Makadara":         (1.0, -0.5),
    "Kibra":            (-1.5, -0.5),
    "Embakasi Central": (2.0,  0.0),
})

# Colour palette (one per distinct colour index)
PALETTE = ["#E05C5C", "#4A90D9", "#5CB85C", "#F0A500",
           "#9B59B6", "#1ABC9C", "#E67E22"]

fig, ax = plt.subplots(figsize=(13, 11))
ax.set_aspect("equal")
ax.axis("off")
ax.set_title(
    f"Nairobi Sub-County Map Colouring – CSP Solution\n"
    f"Minimum colours required: {min_colours}  |  17 Sub-Counties",
    fontsize=13, fontweight="bold", pad=18
)

# Draw edges
drawn = set()
for sc, nbs in NEIGHBOURS.items():
    for nb in nbs:
        edge = tuple(sorted([sc, nb]))
        if edge not in drawn:
            x1, y1 = COORDS[sc]
            x2, y2 = COORDS[nb]
            ax.plot([x1, x2], [y1, y2], color="#cccccc", lw=1.2, zorder=1)
            drawn.add(edge)

# Draw nodes
NODE_R = 0.55
for sc, (cx, cy) in COORDS.items():
    fill_colour = PALETTE[solution[sc] % len(PALETTE)]
    circle = plt.Circle((cx, cy), NODE_R, color=fill_colour,
                         ec="white", lw=1.8, zorder=2)
    ax.add_patch(circle)
    # Abbreviate long names for readability
    label = sc if len(sc) <= 12 else sc.replace(" ", "\n")
    ax.text(cx, cy, label, ha="center", va="center",
            fontsize=6.5, fontweight="bold", color="white", zorder=3,
            multialignment="center")

ax.set_xlim(-5.5, 5.5)
ax.set_ylim(-5.5, 5.5)

# Legend
legend_patches = [
    mpatches.Patch(color=PALETTE[i], label=f"Colour {i + 1}")
    for i in range(min_colours)
]
ax.legend(handles=legend_patches, loc="lower right",
          fontsize=11, title="Colours Used", title_fontsize=11, framealpha=0.9)

plt.tight_layout()
plt.savefig("nairobi_colouring.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nMap saved → nairobi_colouring.png")