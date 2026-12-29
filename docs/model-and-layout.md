# Semantic model and report layout

## Model

Create these single-direction, one-to-many relationships:

| One side | Many side | Active |
| --- | --- | --- |
| `Products[ProductID]` | `Sales[ProductID]` | Yes |
| `Customers[CustomerID]` | `Sales[CustomerID]` | Yes |
| `Calendar[Date]` | `Sales[OrderDate]` | Yes |

Create a date table in Power BI with:

```DAX
Calendar =
    CALENDAR(
        MIN(Sales[OrderDate]),
        MAX(Sales[OrderDate])
    )
```

Mark `Calendar` as the date table using its `Date` column. The generated
transactions span 2024 and 2025 so the prior-year measure has comparison data.

Add the measures in `dax/measures.dax`. Format revenue, profit, and average
order value as currency; format margin and year-over-year change as
percentages.

## Suggested report page

1. KPI cards: Revenue, Gross Profit, Gross Margin %, Total Orders.
2. Monthly line chart: Revenue by `Calendar[Date]` at month level.
3. Bar chart: Gross Profit by product category.
4. Bar chart: Revenue and Gross Margin % by region.
5. Slicers: Calendar year/month, channel, region, and customer segment.
6. Detail table: product, quantity, net sales, cost of goods, and gross profit.

Use the KPI measures rather than re-creating calculations in visuals. Add
accessible titles, units, and alt text; use a high-contrast palette and avoid
encoding the only distinction with color.
