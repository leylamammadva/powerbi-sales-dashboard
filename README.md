# Power BI Sales Performance Dashboard

A reproducible Power BI portfolio project built around fabricated retail
orders. The project will include a deterministic data generator, data-quality
checks, Power Query transformations, DAX measures, and a dashboard build
guide. No customer data is used.

## Questions the report will answer

- How are revenue, gross margin, and order volume changing over time?
- Which product categories and regions contribute the most margin?
- How do discounts relate to revenue and margin?
- Which customers are new or repeat buyers?

## Planned layout

```text
data/             generated source CSVs
src/              deterministic data generation and validation
power-query/      reusable M transformations
dax/              documented measures
docs/             model relationships and report layout
tests/            data quality and metric checks
```

## Build approach

The data and calculations are designed to be reproducible locally. Import the
generated CSVs into Power BI Desktop, apply the included Power Query steps,
create the documented relationships and measures, then follow the report
layout guide. The repository will distinguish tested source data from
Power BI Desktop visual configuration.

## Development

Requires Python 3.11 or newer for generating and validating the synthetic
dataset. Exact commands and the Power BI model setup will be documented with
the first implementation release.

## Privacy

All records are synthetic. Do not replace the sample with personal or
confidential business data before publishing a report.

## License

MIT
