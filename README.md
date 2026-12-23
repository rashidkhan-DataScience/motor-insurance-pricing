# Motor Insurance Pricing

Can a claims forecast look accurate overall and still misprice risk for different groups of drivers?

I tested what happens when a pricing team uses one average claim cost for private and commercial vehicles. Across 559 claims held back for testing, total costs came in **2.6% above forecast**. The breakdown by vehicle use tells a different story.

| Vehicle use | Claims tested | Actual cost compared with forecast |
|---|---:|---:|
| Commercial | 268 | $168,405 above (+11.1%) |
| Private | 291 | $85,321 below (−5.2%) |

Private claims offset roughly half the commercial shortfall. If that pattern holds across the wider portfolio, a single cost assumption could squeeze margins on commercial policies and make private quotes less competitive.

## How I tested it

I checked 10,302 records against their claim flags and selected the 2,746 with a positive claim amount. Some IDs appeared more than once, so I kept each ID in one group to prevent overlap between training and testing.

I compared two forecasts calculated from the 2,187 training records. The median gave a lower average error per claim, but actual costs exceeded its total forecast by 39.9%. I used the mean for the comparison above because the pricing question was how much the insurer would pay out in total.

## Project structure

```text
motor-insurance-pricing/
├── data/                  # Local CSV, excluded from Git
├── src/
│   ├── sources.py         # Read CSV rows and check the file structure
│   └── claims.py          # Validate claim amounts and prepare vehicle fields
├── tests/
│   ├── test_sources.py    # Check missing files and malformed rows
│   └── test_claims.py     # Check claim flags, amounts and separation by ID
├── run.py                 # Split by ID and evaluate the median forecast
└── README.md
```

<details>
<summary>Reproduce the comparison</summary>

Run the tests with Python 3.10 or later. For the benchmark, place an authorised copy of the extract in `data/`.

```bash
python -m unittest discover -v
python run.py data/car_insurance_claim.csv
```

The script reports the median benchmark. Run this Python example from the project root to compare both forecasts on the same test records.

```python
from pathlib import Path
from statistics import mean, median

from run import split
from src.claims import load_claims
from src.sources import CsvSource

_, claims = load_claims(CsvSource(Path("data/car_insurance_claim.csv")))
train, test = split(claims)

for statistic in (median, mean):
    estimate = statistic(c.amount for c in train)
    mae = mean(abs(c.amount - estimate) for c in test)
    print(f"{statistic.__name__} | mean absolute error {mae:,.2f}")
    for group in ("Commercial", "Private", "All"):
        rows = [c for c in test if group == "All" or c.features.car_use == group]
        forecast = estimate * len(rows)
        gap = sum(c.amount for c in rows) - forecast
        print(f"{group}: {len(rows)} claims, {gap:+,.0f} ({gap / forecast:+.1%})")
```

</details>

## Next pricing decision

Should vehicle use be a separate factor in the pricing model? Before recommending a rate change, I’ll test whether the gap persists after accounting for vehicle age, type and large claims. I’ll also bring the 7,556 zero-cost records back into the analysis to estimate the probability of a claim alongside its expected size.
