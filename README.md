test:
   
    overview:
    This Python program optimizes the cutting of stock bars by arranging the required cut lengths 
    into the minimum number of stock bars possible. The goal is to reduce material waste and 
    improve overall stock utilization.

    Algorithm: First Fit Decreasing
        1.Read all required cut sizes and quantities.
        2.Validate that each cut size is less than or equal to the stock length.
        3.Sort all cut pieces in descending order.
        4.Place each cut into the first stock bar with enough remaining space.
        5.If no existing bar can accommodate the cut, create a new stock bar.
        6.Continue until all cuts have been assigned.

    Input:
        stock bar length(given by user in mm)
        Number of different cut sizes
        Cut size (in millimetres)
        Quantity required for each cut size

    Output:
    Production Report

        For each stock bar:

        List of cuts assigned
        Total used length
        Scrap generated
        Utilization percentage
        Global Report
        Stock bar length
        Total bars used
        Total material used
        Total raw material consumed
        Total scrap generated
        Overall utilization percentage
        Overall scrap percentage

test1:

    Overview:
    This Python program optimizes the allocation of steel cut pieces into (fixed-length stock bars) of 12,000 mm.
    It is used to minimize the number of stock bars used and reduce material waste.
    The program also provides detailed production and global utilization reports.

    Algorithm: First fit Decreasing

        1.Read all required cut sizes and quantities.
        2.Validate that each cut size is less than or equal to the stock length.
        3.Sort all cut pieces in descending order.
        4.Place each cut into the first stock bar with enough remaining space.
        5.If no existing bar can accommodate the cut, create a new stock bar.
        6.Continue until all cuts have been assigned.

    Input
        Number of different cut sizes
        Cut size (in millimetres)
        Quantity required for each cut size
        note:stock bar length is fixed as 12000mm. 
    Output

        Production Report

        For each stock bar:

        List of cuts assigned
        Total used length
        Scrap generated
        Utilization percentage
        Global Report
        Stock bar length
        Total bars used
        Total material used
        Total raw material consumed
        Total scrap generated
        Overall utilization percentage
        Overall scrap percentage


test2:

    Overview:
    This Python program optimizes the cutting of 12,000 mm stock bars. The objective is to minimize material 
    waste by placing each cut into the stock bar that leaves the least remaining space while still accommodating the cut.
    The program generates detailed production and overall utilization reports.

    Algorithm: Best fit Decreasing

        1.Read all cut sizes and their quantities.
        2.Validate that each cut size does not exceed the stock length.
        3.Sort all cut pieces in descending order.
        4.For each cut piece:
        5.Check every existing stock bar.
        6.Select the bar that leaves the least remaining space after placing the cut.
        7.If no suitable bar exists, create a new stock bar.
        8.Continue until all cut pieces have been allocated.


    Input:
        Number of different cut sizes
        Cut size (in millimetres)
        Quantity required for each cut size

    Output:

    Production Report

        For each stock bar, the following details are displayed:

        List of assigned cuts
        Total used length
        Scrap generated
        Utilization percentage
        Global Metrics

    The final report includes:

        Stock bar length
        Total bars used
        Total material used
        Total raw material consumed
        Total scrap generated
        Overall utilization percentage
        Overall scrap percentage

test3:
   
    Overview:
    This Python program solves the Cutting Stock Problem using the Branch and Bound algorithm.
    It determines the minimum number of 12,000 mm stock bars required to satisfy all cutting requirements
    while minimizing material waste. Branch and Bound systematically explores possible cutting arrangements 
    and prunes unnecessary search paths to find an optimal solution.

    Algorithm:Branch and Bound

        1.Read all cut sizes and quantities.
        2.Validate that each cut size does not exceed the stock bar length.
        3.Sort the cut pieces in descending order to improve pruning efficiency.
        4.Recursively assign each cut piece to:
        5.An existing stock bar with sufficient remaining space, or
        6.A newly created stock bar.
        7.Keep track of the best solution (minimum number of stock bars).
        8.Prune search branches whenever the current solution cannot improve upon the best solution found so far.
        9.After exploring all feasible combinations, return the optimal cutting plan.

    Input:
        Number of different cut sizes
        Cut size (in millimetres)
        Quantity required for each cut size

    Output:

    Optimal Cutting Plan

        For each stock bar, the following details are displayed:

        List of assigned cuts
        Total used length
        Scrap generated
        Utilization percentage
        Global Metrics

    The final report includes:

        Stock bar length
        Total bars used
        Total material used
        Total raw material consumed
        Total scrap generated
        Overall utilization percentage
        Overall scrap percentage

test4:

    Overview:
        This Python program optimizes the cutting of fixed-length stock bars using a solution generation and 
        ranking approach. It reads cutting requirements from a JSON file, generates multiple feasible cutting patterns, 
        removes duplicate solutions, evaluates each solution based on material utilization and scrap, and exports
        the best solution to an output JSON report.

    Algorithm
        1. Read Input Data
        (Load stock length and demand information from input.json.)
        2. Generate Feasible Solutions
        3. Remove Duplicate Solutions
        4. Evaluate Solutions and calculate:
            Number of stock bars used
            Total material used
            Total scrap generated
            Material utilization percentage
        5. Rank Solutions
            Solutions are ranked by:
                Minimum number of stock bars
                Minimum scrap
                Maximum utilization
        6. Export Best Solution as json file

    Input 
        input.json(Contains stock length and cutting requirements).

    Output 
    output.json(Contains the optimized cutting plan and performance metrics)

test5:

    Overview
        This Python program solves the Cutting Stock Problem using the Branch and Bound algorithm. 
        It reads cutting requirements from a CSV file, generates multiple feasible cutting solutions,
        removes duplicate solutions, ranks them based on efficiency, and exports the results to a JSON file.

        The program identifies the best cutting arrangement by minimizing the number of stock bars used, 
        reducing material scrap, and maximizing stock utilization. It also stores multiple feasible solutions 
        for comparison and analysis.

    Algorithm: Branch and Bound 

        1. Read Input Data(Load cut lengths and quantities from input.csv)

        2. Branch and Bound Search
            Recursively allocate cut pieces into stock bars.
            Try placing each piece into existing stock bars.
            Open a new stock bar only when necessary.
            Use pruning techniques to eliminate search paths that cannot improve the current best solution.
            Limit the number of generated solutions using the configurable MAX_SOLUTIONS parameter.
        3. Remove Duplicate Solutions

        4. Evaluate and Rank Solutions based on:
            Number of stock bars used
            Total scrap generated
            Overall material utilization

            Solutions are ranked in order of:
                Minimum stock bars
                Minimum scrap
                Maximum utilization
        6. Generate Output as json file.

    Input:
    give the data Contains stock length and cutting requirements as a csv file(input.csv)

    output:
    the code will generate a json file as the output containg all the possible solution and the best optimal solution 
    with their cuts.(output.json)

