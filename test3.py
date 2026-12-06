# Branch and Bound Cutting Stock Problem
# Finds the minimum number of 12000 mm stock bars required

STOCK_LENGTH = 12000

# -------------------------
# INPUT
# -------------------------

n = int(input("Enter number of different cut sizes: "))

pieces = []

for i in range(n):
    size = int(input(f"\nEnter cut size {i+1} (mm): "))
    qty = int(input(f"Enter quantity required for {size} mm: "))

    if size > STOCK_LENGTH:
        print(f"Error: {size} exceeds stock length.")
        exit()

    pieces.extend([size] * qty)

# Sort descending for better pruning
pieces.sort(reverse=True)

# -------------------------
# BRANCH AND BOUND
# -------------------------

best_solution = None
best_bar_count = float('inf')


def branch_and_bound(index, bars):
    global best_solution, best_bar_count

    # All pieces allocated
    if index == len(pieces):

        if len(bars) < best_bar_count:
            best_bar_count = len(bars)

            # Deep copy
            best_solution = [bar[:] for bar in bars]

        return

    # Prune
    if len(bars) >= best_bar_count:
        return

    piece = pieces[index]

    # Try placing in existing bars
    for i in range(len(bars)):

        if sum(bars[i]) + piece <= STOCK_LENGTH:

            bars[i].append(piece)

            branch_and_bound(index + 1, bars)

            bars[i].pop()

    # Try opening new bar
    bars.append([piece])

    branch_and_bound(index + 1, bars)

    bars.pop()


# Start search
branch_and_bound(0, [])

# -------------------------
# REPORT
# -------------------------

print("\n" + "=" * 70)
print("OPTIMAL CUTTING PLAN (BRANCH AND BOUND)")
print("=" * 70)

total_scrap = 0
total_used_material = 0

for bar_no, bar in enumerate(best_solution, start=1):

    used = sum(bar)
    scrap = STOCK_LENGTH - used
    utilization = (used / STOCK_LENGTH) * 100

    total_scrap += scrap
    total_used_material += used

    print(f"\nBar {bar_no}")
    print(f"Cuts        : {bar}")
    print(f"Used Length : {used} mm")
    print(f"Scrap       : {scrap} mm")
    print(f"Utilization : {utilization:.2f}%")

# -------------------------
# GLOBAL METRICS
# -------------------------

total_bars = len(best_solution)
total_stock_used = total_bars * STOCK_LENGTH

overall_utilization = (
    total_used_material / total_stock_used
) * 100

overall_scrap_percentage = (
    total_scrap / total_stock_used
) * 100

print("\n" + "=" * 70)
print("GLOBAL METRICS")
print("=" * 70)

print(f"Stock Length            : {STOCK_LENGTH} mm")
print(f"Total Bars Used         : {total_bars}")
print(f"Total Material Used     : {total_used_material} mm")
print(f"Total Raw Material      : {total_stock_used} mm")
print(f"Total Scrap Generated   : {total_scrap} mm")
print(f"Overall Utilization     : {overall_utilization:.2f}%")
print(f"Overall Scrap %         : {overall_scrap_percentage:.2f}%")