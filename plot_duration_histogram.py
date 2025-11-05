import matplotlib.pyplot as plt
import numpy as np

# Data: Interval ranges and the corresponding count of occurrences
intervals = [
    (0.0, 0.1),
    (0.1, 0.2),
    (0.2, 0.3),
    (0.3, 0.4),
    (0.4, 0.5),
    (0.5, 0.6),
    (0.6, 0.7),
    (0.7, 0.8),
    (0.8, 0.9),
    (0.9, 1.0),
    (1.0, 1.1),
    (1.1, 1.2),
    (1.2, 1.3),
    (1.3, 1.4),
    (1.4, 1.5),
    (1.5, 1.6),
    (1.6, 1.7),
    (1.7, 1.8),
    (1.8, 1.9),
    (1.9, 2.0)
]

counts = [
    0, 0, 7510, 8094, 4676, 10903, 5321, 2525, 1440, 716,
    369, 192, 120, 63, 34, 32, 19, 5, 4, 1
]

# Plotting the histogram
interval_start = [i[0] for i in intervals]
interval_end = [i[1] for i in intervals]

# Create the x positions of the bars
x_positions = np.arange(len(intervals))

# Plot
plt.bar(x_positions, counts, width=0.7, align='center', color='skyblue', edgecolor='black')

# Labeling
plt.xticks(x_positions, [f"{start}-{end}" for start, end in intervals], rotation=45)
plt.xlabel('Time Interval (milliseconds)')
plt.ylabel('Frequency')
plt.title('Time Interval Distribution Histogram')
plt.tight_layout()

# Show the plot
plt.show()






