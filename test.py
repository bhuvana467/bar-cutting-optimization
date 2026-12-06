#input stock bar length
stock_length = int(input("Enter stock bar length: "))
n = int(input("Enter number of different cut sizes: "))

pieces = []
#input the required size and quantity
for i in range(n):
    size = int(input(f"\nEnter cut size {i+1}: "))
    qty = int(input(f"Enter quantity required for {size}m: "))

    for _ in range(qty):
        pieces.append(size)


pieces.sort(reverse=True)

#first fit Decreasing
#each seperate bars are stored in bar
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


total_scrap = 0
total_used_material = 0 

#calculation of material used,scrap and utilization

for i, bar in enumerate(bars, start=1):

    used = sum(bar)
    scrap = stock_length - used
    utilization = (used / stock_length) * 100

    total_scrap += scrap
    total_used_material += used

    print(f"\nBar {i}")
    print(f"Cuts        : {bar}")
    print(f"Used Length : {used}")
    print(f"Scrap       : {scrap}")
    print(f"Utilization : {utilization:.2f}%")


total_bars = len(bars)
total_stock_used = total_bars * stock_length
overall_utilization = (
    total_used_material / total_stock_used
) * 100

print(f"Stock Bar Length       : {stock_length}")
print(f"Total Bars Used        : {total_bars}")
print(f"Total Material Used    : {total_used_material}")
print(f"Total Stock Available  : {total_stock_used}")
print(f"Total Scrap Generated  : {total_scrap}")
print(f"Overall Utilization    : {overall_utilization:.2f}%")