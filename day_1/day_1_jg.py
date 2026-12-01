import pandas as pd
import numpy as np
 
ids = pd.read_csv("data/day_1.txt", sep=" ")

id_vals = np.array(ids.iloc[:,0])

sorted_id_vals = np.sort(id_vals)

max_ids_list = [0, 0, 0]
max_counts = [0, 0, 0]

for i in range(1, len(sorted_id_vals), 1):
    print(sorted_id_vals[i])
    if sorted_id_vals[i] == sorted_id_vals[i-1]:
        j += 1
    else:
        min_val = min(max_counts)
        if (j > min_val):
            max_ids_list[max_counts.index(min_val)] = sorted_id_vals[i-1]
            max_counts[max_counts.index(min_val)] = j
        j = 1

min_ids_list = [0, 0, 0]
min_counts = [10, 10, 10]

for i in range(1, len(sorted_id_vals), 1):
    print(sorted_id_vals[i])
    if sorted_id_vals[i] == sorted_id_vals[i-1]:
        j += 1
    else:
        max_val = max(min_counts)
        if (j < max_val):
            min_ids_list[min_counts.index(max_val)] = sorted_id_vals[i-1]
            min_counts[min_counts.index(max_val)] = j
        j = 1

