import csv
import json
import os

# ==================================================
# CONFIGURATION
# ==================================================

STOCK_LENGTH = 12000
MAX_SOLUTIONS = 20

# ==================================================
# READ INPUT CSV
# ==================================================

current_dir = os.path.dirname(__file__)

input_file = os.path.join(
    current_dir,
    "input.csv"
)

pieces = []

with open(
    input_file,
    "r",
    encoding="utf-8"
) as file:

    reader = csv.DictReader(file)

    for row in reader:

        size = int(row["length"])
        qty = int(row["quantity"])

        if size > STOCK_LENGTH:

            raise ValueError(
                f"Piece {size} exceeds stock length {STOCK_LENGTH}"
            )

        pieces.extend(
            [size] * qty
        )

pieces.sort(reverse=True)

print(f"Total Pieces Loaded : {len(pieces)}")

# ==================================================
# BRANCH AND BOUND
# ==================================================

all_solutions = []
best_bar_count = float("inf")


def branch_and_bound(
    index,
    bars,
    remaining
):

    global best_bar_count

    if len(all_solutions) >= MAX_SOLUTIONS:
        return

    if index == len(pieces):

        solution = [
            bar[:]
            for bar in bars
        ]

        all_solutions.append(
            solution
        )

        if len(bars) < best_bar_count:
            best_bar_count = len(bars)

        return

    # Bounding
    if len(bars) > best_bar_count:
        return

    piece = pieces[index]

    used_spaces = set()

    # Try existing bars
    for i in range(len(bars)):

        if remaining[i] >= piece:

            if remaining[i] in used_spaces:
                continue

            used_spaces.add(
                remaining[i]
            )

            bars[i].append(piece)
            remaining[i] -= piece

            branch_and_bound(
                index + 1,
                bars,
                remaining
            )

            remaining[i] += piece
            bars[i].pop()

    # Open new bar
    bars.append([piece])

    remaining.append(
        STOCK_LENGTH - piece
    )

    branch_and_bound(
        index + 1,
        bars,
        remaining
    )

    bars.pop()
    remaining.pop()


# ==================================================
# RUN SEARCH
# ==================================================

branch_and_bound(
    index=0,
    bars=[],
    remaining=[]
)

# ==================================================
# REMOVE DUPLICATES
# ==================================================

unique_solutions = []
seen = set()

for solution in all_solutions:

    normalized = tuple(
        sorted(
            tuple(sorted(bar))
            for bar in solution
        )
    )

    if normalized not in seen:

        seen.add(normalized)

        unique_solutions.append(
            solution
        )

# ==================================================
# ANALYZE SOLUTIONS
# ==================================================

ranked_solutions = []

for solution in unique_solutions:

    total_used = sum(
        sum(bar)
        for bar in solution
    )

    total_bars = len(solution)

    total_stock = (
        total_bars
        * STOCK_LENGTH
    )

    total_scrap = (
        total_stock
        - total_used
    )

    utilization = (
        total_used
        / total_stock
    ) * 100

    ranked_solutions.append({

        "bars": solution,

        "bar_count": total_bars,

        "scrap": total_scrap,

        "utilization": utilization
    })

# ==================================================
# SORT SOLUTIONS
# ==================================================

ranked_solutions.sort(

    key=lambda x: (

        x["bar_count"],

        x["scrap"],

        -x["utilization"]
    )
)

if not ranked_solutions:

    raise Exception(
        "No feasible solution found."
    )

# ==================================================
# ALL SOLUTION SUMMARY
# ==================================================
all_solution_details = []

for idx, sol in enumerate(
    ranked_solutions,
    start=1
):

    solution_bars = []

    total_used = 0
    total_scrap = 0

    for bar_no, bar in enumerate(
        sol["bars"],
        start=1
    ):

        used = sum(bar)

        scrap = STOCK_LENGTH - used

        util = (
            used / STOCK_LENGTH
        ) * 100

        total_used += used
        total_scrap += scrap

        solution_bars.append({

            "bar_number": bar_no,

            "cuts": bar,

            "used_length": used,

            "scrap": scrap,

            "utilization": round(
                util,
                2
            )
        })

    all_solution_details.append({

        "solution_id": idx,

        "bars_used": sol["bar_count"],

        "total_material":
            sol["bar_count"] * STOCK_LENGTH,

        "material_used":
            total_used,

        "scrap":
            total_scrap,

        "utilization":
            round(
                sol["utilization"],
                2
            ),

        "cutting_blueprint":
            solution_bars
    })

# ==================================================
# BEST SOLUTION
# ==================================================

best = ranked_solutions[0]

total_used = 0
total_scrap = 0

bar_details = []

for i, bar in enumerate(
    best["bars"],
    start=1
):

    used = sum(bar)

    scrap = (
        STOCK_LENGTH
        - used
    )

    utilization = (
        used
        / STOCK_LENGTH
    ) * 100

    total_used += used
    total_scrap += scrap

    bar_details.append({

        "bar_number": i,

        "cuts": bar,

        "used_length": used,

        "scrap": scrap,

        "utilization": round(
            utilization,
            2
        )
    })

total_stock = (
    best["bar_count"]
    * STOCK_LENGTH
)

overall_utilization = (
    total_used
    / total_stock
) * 100

overall_scrap_percentage = (
    total_scrap
    / total_stock
) * 100

# ==================================================
# OUTPUT JSON
# ==================================================
#8,700,17

output = {

    "all_solutions":
        all_solution_details,

    "best_solution": {

        "bars_used":
            best["bar_count"],

        "scrap":
            total_scrap,

        "utilization":
            round(
                overall_utilization,
                2
            )
    },

    "global_metrics": {

        "stock_length":
            STOCK_LENGTH,

        "total_bars_used":
            best["bar_count"],

        "total_raw_material":
            total_stock,

        "total_material_used":
            total_used,

        "total_scrap_generated":
            total_scrap,

        "overall_utilization":
            round(
                overall_utilization,
                2
            ),

        "overall_scrap_percentage":
            round(
                overall_scrap_percentage,
                2
            )
    },

    "cutting_blueprint":
        bar_details
}

# ==================================================
# SAVE OUTPUT
# ==================================================

output_file = os.path.join(
    current_dir,
    "output.json"
)

with open(
    output_file,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        output,
        file,
        indent=4
    )

print()
print("=" * 60)
print("Optimization Completed")
print("=" * 60)
print(f"Solutions Generated : {len(ranked_solutions)}")
print(f"Best Bars Used      : {best['bar_count']}")
print(f"Total Scrap         : {total_scrap}")
print(f"Utilization         : {overall_utilization:.2f}%")
print()
print("Output saved to:")
print(output_file)

