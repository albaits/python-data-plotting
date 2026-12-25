# python-data-plotting

![Average numeracy score before and after the lesson](figures/01_opsi_numeracy.png)

Small Python charts made from data I actually worked with: two school research projects and my own website.
I'm using them to learn matplotlib.

## Charts

| Script | What it shows | What I practised |
| --- | --- | --- |
| `01_opsi_numeracy.py` | Numeracy score of 88 fifth graders before and after a game-based geometry lesson (OPSI 2023) | Reading a CSV, bar charts, direct labels |
| `02_wysii_co2.py` | CO₂ in vehicle exhaust without and with our natural-adsorbent filter (WYSII 2024) | Percentage change |
| `03_github_commits.py` | Commits per day to [my website](https://albaits.github.io) | Reading data from an API, dates |

![CO2 without and with the filter](figures/02_wysii_co2.png)

![Commits per day](figures/03_github_commits.png)

## Run it

You need Python 3.10 or newer.

```bash
pip install -r requirements.txt
python 01_opsi_numeracy.py
python 02_wysii_co2.py
python 03_github_commits.py   # needs internet
```

Each script saves its chart in `figures/`.

## About the data

- The OPSI and WYSII files only hold the summary numbers we reported, not the raw measurements. That means the charts can't show spread or uncertainty.
- The OPSI lesson had no comparison class in this data, so the chart shows a change, not proof of what caused it.
- WYSII 2024 was a team project.

## Credits

By Irsyad Alba'its Maulazzaki, Materials and Metallurgical Engineering, ITS Surabaya.
The code was written with help from Claude (AI).
