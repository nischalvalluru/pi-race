# pi-race

Four ways of estimating π in Python, compared on accuracy and speed.

## The methods

| Function | Method | Idea |
|---|---|---|
| `darts(n)` | Monte Carlo | The fraction of random points in a square that land inside its circle is π/4. |
| `buffon(n)` | Buffon's needle | The chance that a dropped needle crosses a line is 2L/(tπ), for L ≤ t. |
| `leibniz(n)` | Leibniz series | π/4 = 1 − 1/3 + 1/5 − 1/7 + … |
| `machin(n)` | Machin's formula | π/4 = 4 arctan(1/5) − arctan(1/239) |

`buffon` does not use π to pick the needle's angle. It picks random points until one falls inside a quarter circle, then takes sin θ from that point.

## Running it

```bash
python3 -m pip install -r requirements.txt
python3 pi_race.py
```

The script prints each method's absolute error, then the average time in seconds for one call.

## Sample results (n = 1000)

| Method | Absolute error | Time per call (ms) |
|---|---|---|
| Machin | 0.0000000000000009 | 0.36 |
| Leibniz | 0.001 | 0.10 |
| Darts | 0.039 | 0.40 |
| Buffon | 0.059 | 0.30 |

The errors for darts and Buffon are averages over 100 runs. Their results change from run to run, and timings depend on the computer.

## What I found

- All four take O(n) time, but their errors shrink at very different rates.
- The error of the two random methods falls roughly as 1/√n.
- The Leibniz error falls roughly as 1/n.
- Machin gains about 1.4 correct digits per term, until it reaches the limit of Python's floating-point numbers.

## Licence

MIT. See [LICENSE](LICENSE).
