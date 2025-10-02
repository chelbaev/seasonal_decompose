<div align="center">
  <h1>Seasonal decompose library</h1>
  <em>Make your Sseasonal decompose</em>
  <br />
  <br />
  <p align="center">
    <a href="#"/>
      <img src="https://img.shields.io/badge/python-3.10-blue">
    </a>
  </p>
</div>

##### Development

- Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and sync environment:

```
uv sync --frozen --all-extras
```

- Activate project environment:

```
source .venv/bin/activate
```

#### Usage

- You can see example in examples folder

- seasonal_decompose
```commandline
from seasonal_decompose import seasonal_decompose
```

```commandline
Creates a time series and make seasonal decompose
    
Parameters:
    start_date : Start date ('YYYY-MM-DD').
    periods : Number of time points.
    freq : frequency.
    value_min : Minimum value of random numbers.
    value_max : Maximum value of random numbers.

    Return DecomposeResult

```