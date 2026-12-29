# Power BI Sales Performance Dashboard

A reproducible Power BI project built around fabricated retail orders. It
includes a deterministic data generator, generated CSV dimensions and facts,
Power Query transformations, documented DAX measures, and a report layout.
No customer data is used.

## Questions the report answers

- How are revenue, gross margin, and order volume changing over time?
- Which product categories and regions contribute the most margin?
- How do discounts relate to revenue and margin?
- Which customers are repeat buyers?

## Generate the dataset

Requires Python 3.11 or newer.

```powershell
py src\generate_data.py
```

The fixed-seed generator writes `sales.csv`, `products.csv`, and
`customers.csv` to `data/generated/`. The sample files are committed so the
dashboard can be explored without running Python.

Run the reproducibility and data-quality checks with:

```powershell
py -m pip install -r requirements-dev.txt
pytest
```

## Build the report in Power BI Desktop

1. Open a blank report and create a text parameter named `pDataFolder` with the
   local path to `data/generated/` (include the trailing slash).
2. Create the `Sales`, `Products`, and `Customers` queries from
   `power-query/`; set their privacy level to organizational or public for
   this fabricated data.
3. Use the relationships and date-table expression in
   `docs/model-and-layout.md`.
4. Add the measures from `dax/measures.dax` and follow the page layout guide.

This repository contains source data and model/report instructions; Power BI
Desktop's binary `.pbix` file is intentionally not committed.

## Privacy

All records are synthetic IDs and generated transactions. Do not replace the
sample with personal or confidential business data before publishing a report.

## License

MIT
