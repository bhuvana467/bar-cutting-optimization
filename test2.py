# Fixed stock length (12m = 12000mm)
stock_length = 12000

n = int(input("Enter number of different cut sizes: "))

pieces = []

# Input
for i in range(n):
    size = int(input(f"\nEnter cut size {i+1} (mm): "))
    qty = int(input(f"Enter quantity required for {size} mm: "))

    if size > stock_length:
        print(f"Error: {size} exceeds stock length.")
        exit()

    pieces.extend([size] * qty)

# Decreasing order
pieces.sort(reverse=True)

# Best Fit Decreasing
bars = []

for piece in pieces:

    best_bar_index = -1
    minimum_remaining = stock_length + 1

    # Check every existing bar
    for i, bar in enumerate(bars):

        used = sum(bar)

        if used + piece <= stock_length:

            remaining_after_fit = stock_length - (used + piece)

            # Choose the bar with least remaining space
            if remaining_after_fit < minimum_remaining:
                minimum_remaining = remaining_after_fit
                best_bar_index = i

    # If a suitable bar was found
    if best_bar_index != -1:
        bars[best_bar_index].append(piece)

    # Otherwise open a new bar
    else:
        bars.append([piece])

# --------------------------
# REPORT
# --------------------------

total_scrap = 0
total_used_material = 0

print("\n" + "=" * 60)
print("BEST FIT DECREASING REPORT")
print("=" * 60)

for bar_no, bar in enumerate(bars, start=1):

    used = sum(bar)
    scrap = stock_length - used
    utilization = (used / stock_length) * 100

    total_scrap += scrap
    total_used_material += used

    print(f"\nBar {bar_no}")
    print(f"Cuts        : {bar}")
    print(f"Used Length : {used} mm")
    print(f"Scrap       : {scrap} mm")
    print(f"Utilization : {utilization:.2f}%")

# Global Metrics
total_bars = len(bars)
total_stock_used = total_bars * stock_length

overall_utilization = (
    total_used_material / total_stock_used
) * 100

overall_scrap_percentage = (
    total_scrap / total_stock_used
) * 100

print("\n" + "=" * 60)
print("GLOBAL METRICS")
print("=" * 60)

print(f"Stock Length            : {stock_length} mm")
print(f"Total Bars Used         : {total_bars}")
print(f"Total Material Used     : {total_used_material} mm")
print(f"Total Raw Material      : {total_stock_used} mm")
print(f"Total Scrap Generated   : {total_scrap} mm")
print(f"Overall Utilization     : {overall_utilization:.2f}%")
print(f"Overall Scrap %         : {overall_scrap_percentage:.2f}%")