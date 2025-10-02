from seasonal_decompose import seasonal_decompose
from matplotlib import pyplot as plt

result = seasonal_decompose(start_date = "2024-01-10",
                    periods = 200,
                    freq = "D",
                    value_min = -1.0,
                    value_max = 2.0)

result.plot()
plt.show()
