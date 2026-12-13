# Delivery root-cause investigation — real Olist data

This project analyses **real anonymized historical commercial records**, according to the dataset publisher, not generated data. The source is Olist's Brazilian e-commerce marketplace, **not the fictional Kolkata trucking firm**. It cannot supply the assignment's vehicle records, renamed hubs, route/warehouse scans, real timezone normalization or true customer segments; those limitations are explicit in the report. The historical decline was selected after inspecting quarter rates, and causal root causes cannot be proven from these records alone.

## Source and license

- Original: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), 2016–2018. The publisher describes it as real anonymized commercial data.
- Reproducible mirror: [infobarbosa/dataset-olist](https://github.com/infobarbosa/dataset-olist), commit `6e7f3d9b614655007f94dda9063ac3d5fb14fed9`. The mirror describes the gzip contents as unchanged from the original. Per-file SHA-256 hashes of the **compressed mirror files** appear in [summary.json](reports/summary.json); they verify reproducibility against this mirror, not independent authenticity against the publisher's files.
- Data license: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — attribution, noncommercial and share-alike. Attribute Olist and retain license/terms for adapted material. Raw files are not redistributed here; review terms before any reuse.
- We use five tables: orders, customers, order items, products and sellers. Source row counts are 99,441; 99,441; 112,650; 32,951; and 3,095 respectively. These are **not 1.5 million shipment/scan rows**. Other files in the Olist dataset were not needed and are not analyzed.

## Deliverables

- [DOCX report](reports/Logistics_Root_Cause_Report.docx) and [two-page management memo](reports/Management_Memo.docx)
- [Executed analysis notebook](notebooks/Analysis.ipynb)
- [Investigation protocol](HYPOTHESES.md) and [hypothesis log](reports/hypothesis_log.md)
- [Driver tree](reports/driver_tree.png), [weekly retrospective view](reports/weekly_warning.png)
- [Statistical tests](reports/hypothesis_tests.csv), [accounting bridge](reports/driver_tree.csv), [breakdowns](reports/breakdowns.csv), [weekly data](reports/weekly_warning.csv), and [source hashes and summary](reports/summary.json)

## Reproduce

Python 3.11+; download the pinned public mirror and install dependencies from the repository root:

```bash
mkdir -p data
git clone https://github.com/infobarbosa/dataset-olist.git data/olist-mirror
git -C data/olist-mirror checkout 6e7f3d9b614655007f94dda9063ac3d5fb14fed9
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python src/real_analysis.py
python -m unittest discover -s tests -v
```

Alternatively download the original source from Kaggle and place gzip CSVs under `data/olist-mirror/data/` using the names in the script. Raw files are ignored by Git. The notebook can run from the root or `notebooks/` after data download.

## Interpretation

2017 Q3 → 2017 Q4 → 2018 Q1 was chosen **after inspecting the data**, and 2018 Q2 subsequently recovered. The unit is a delivered order. On time means the actual delivery **calendar date** is no later than the estimated delivery date; source times are timezone-naive. Analyses exclude undelivered and date-missing orders, potentially biasing rates. Item-level data are aggregated before joining; first-item category and seller state are proxies for multi-item orders. Repeat customers are identified only within available history. The state bridge adds to 100% by construction and is not causal. The weekly chart uses eventual delivery outcomes rather than an as-of snapshot and is not a valid real-time or four-week-ahead alert. Hypotheses are exploratory and p-values ignore clustering/multiple testing. Targets are proposed, not results achieved.
