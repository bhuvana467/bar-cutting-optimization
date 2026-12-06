import json
import os


current_dir = os.path.dirname(__file__)
input_file = os.path.join(current_dir, "input.json")


print("Reading from:", input_file)


with open(input_file, "r") as file:
   content = file.read()


print("First 100 characters:")
print(content[:100])


data = json.loads(content)


STOCK_LENGTH = data["stock_length"]


pieces = []


for item in data["demands"]:


   size = item["length"]
   qty = item["quantity"]


   if size > STOCK_LENGTH:
       print(f"Error: {size} exceeds stock length.")
       exit()


   pieces.extend([size] * qty)


# Sort descending
pieces.sort(reverse=True)


# -----------------------------
# STORE ALL SOLUTIONS
# -----------------------------
all_solutions = []


MAX_SOLUTIONS = 100


# -----------------------------
# GENERATE SOLUTIONS
# -----------------------------
def generate_solutions(index, bars, remaining):


   global all_solutions


   if len(all_solutions) >= MAX_SOLUTIONS:
       return


   if index == len(pieces):


       solution = [bar[:] for bar in bars]
       all_solutions.append(solution)


       return


   piece = pieces[index]


   # Try existing bars
   for i in range(len(bars)):


       if remaining[i] >= piece:


           bars[i].append(piece)
           remaining[i] -= piece


           generate_solutions(
               index + 1,
               bars,
               remaining
           )


           remaining[i] += piece
           bars[i].pop()


   # Open new bar
   bars.append([piece])
   remaining.append(STOCK_LENGTH - piece)


   generate_solutions(
       index + 1,
       bars,
       remaining
   )


   bars.pop()
   remaining.pop()


# -----------------------------
# RUN OPTIMIZATION
# -----------------------------
generate_solutions(
   index=0,
   bars=[],
   remaining=[]
)


# -----------------------------
# REMOVE DUPLICATES
# -----------------------------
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
       unique_solutions.append(solution)


# -----------------------------
# ANALYZE SOLUTIONS
# -----------------------------
ranked_solutions = []


for solution in unique_solutions:


   total_used = sum(
       sum(bar)
       for bar in solution
   )


   total_bars = len(solution)


   total_stock = (
       total_bars * STOCK_LENGTH
   )


   total_scrap = (
       total_stock - total_used
   )


   utilization = (
       total_used / total_stock
   ) * 100


   ranked_solutions.append({
       "bars": solution,
       "bar_count": total_bars,
       "scrap": total_scrap,
       "utilization": utilization
   })


# -----------------------------
# SORT SOLUTIONS
# -----------------------------
ranked_solutions.sort(
   key=lambda x: (
       x["bar_count"],
       x["scrap"],
       -x["utilization"]
   )
)


# -----------------------------
# BEST SOLUTION
# -----------------------------
best = ranked_solutions[0]


total_used = 0
total_scrap = 0


bar_details = []


for i, bar in enumerate(
   best["bars"],
   start=1
):


   used = sum(bar)
   scrap = STOCK_LENGTH - used


   utilization = (
       used / STOCK_LENGTH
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
   best["bar_count"] * STOCK_LENGTH
)


overall_utilization = (
   total_used / total_stock
) * 100


overall_scrap_percentage = (
   total_scrap / total_stock
) * 100


# -----------------------------
# CREATE OUTPUT JSON
# -----------------------------
output = {
   "global_metrics": {
       "stock_length": STOCK_LENGTH,
       "total_bars_used": best["bar_count"],
       "total_raw_material": total_stock,
       "total_material_used": total_used,
       "total_scrap_generated": total_scrap,
       "overall_utilization": round(
           overall_utilization,
           2
       ),
       "overall_scrap_percentage": round(
           overall_scrap_percentage,
           2
       )
   },
   "cutting_blueprint": bar_details
}


# -----------------------------
# WRITE OUTPUT FILE
# -----------------------------
with open(
   "output.json",
   "w"
) as file:


   json.dump(
       output,
       file,
       indent=4
   )


print("Optimization completed.")
print("Report saved to output.json")

