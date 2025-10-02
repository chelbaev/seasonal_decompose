from statsmodels.tsa.seasonal import seasonal_decompose as sd
from statsmodels.tsa.seasonal import DecomposeResult

from seasonal_decompose.da14 import generate_time_series

def seasonal_decompose( start_date: str = "2024-01-01",
                        periods: int = 100,
                        freq: str = "D",
                        value_min: float = 0.0,
                        value_max: float = 1.0) -> DecomposeResult:
    """Creates a time series and make seasonal decompose
    
    Parameters:
    start_date : Start date ('YYYY-MM-DD').
    periods : Number of time points.
    freq : frequency.
    value_min : Minimum value of random numbers.
    value_max : Maximum value of random numbers.

    Return DecomposeResult

    """
    df = generate_time_series(  start_date = start_date,
                                periods = periods,
                                freq = freq,
                                value_min = value_min,
                                value_max = value_max)
    result = sd(df['value'], period=1)

    return result