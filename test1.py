# Fixed stock bar length
stock_length = 12000

n = int(input("Enter number of different cut sizes: "))

pieces = []

for i in range(n):
    size = int(input(f"\nEnter cut size {i+1} (in mm): "))
    qty = int(input(f"Enter quantity required for {size} mm: "))

    # Validation
    if size > stock_length:
        print(f"Error: {size} mm exceeds stock length of {stock_length} mm")
        exit()

    for _ in range(qty):
        pieces.append(size)

# First-Fit Decreasing
pieces.sort(reverse=True)

bars = []

for piece in pieces:

    placed = False

    for bar in bars:
        if sum(bar) + piece <= stock_length:
            bar.append(piece)
            placed = True
            break

    if not placed:
        bars.append([piece])

# Analysis
total_scrap = 0
total_used_material = 0

print("\nPRODUCTION REPORT")
print("-" * 50)

for i, bar in enumerate(bars, start=1):

    used = sum(bar)
    scrap = stock_length - used
    utilization = (used / stock_length) * 100

    total_scrap += scrap
    total_used_material += used

    print(f"\nBar {i}")
    print(f"Cuts        : {bar}")
    print(f"Used Length : {used} mm")
    print(f"Scrap       : {scrap} mm")
    print(f"Utilization : {utilization:.2f}%")

# Global Report
total_bars = len(bars)
total_stock_used = total_bars * stock_length

overall_utilization = (
    total_used_material / total_stock_used
) * 100

overall_scrap_percentage = (
    total_scrap / total_stock_used
) * 100

print("\n" + "-" * 50)
print("GLOBAL REPORT")
print("-" * 50)

print(f"Stock Length            : {stock_length} mm")
print(f"Total Bars Used         : {total_bars}")
print(f"Total Material Used     : {total_used_material} mm")
print(f"Total Raw Material      : {total_stock_used} mm")
print(f"Total Scrap Generated   : {total_scrap} mm")
print(f"Overall Utilization     : {overall_utilization:.2f}%")
print(f"Overall Scrap %         : {overall_scrap_percentage:.2f}%")