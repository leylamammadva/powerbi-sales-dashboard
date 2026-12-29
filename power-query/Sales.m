let
    Source = Csv.Document(
        File.Contents(pDataFolder & "sales.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(
        Headers,
        {
            {"OrderLineID", type text},
            {"OrderID", type text},
            {"OrderDate", type date},
            {"CustomerID", type text},
            {"ProductID", type text},
            {"Region", type text},
            {"Channel", type text},
            {"Quantity", Int64.Type},
            {"DiscountPct", Percentage.Type}
        },
        "en-US"
    ),
    ProductJoin = Table.NestedJoin(Typed, {"ProductID"}, Products, {"ProductID"}, "Product", JoinKind.LeftOuter),
    ProductDetails = Table.ExpandTableColumn(
        ProductJoin,
        "Product",
        {"ProductName", "Category", "UnitPrice", "UnitCost"},
        {"ProductName", "Category", "UnitPrice", "UnitCost"}
    ),
    CustomerJoin = Table.NestedJoin(ProductDetails, {"CustomerID"}, Customers, {"CustomerID"}, "Customer", JoinKind.LeftOuter),
    CustomerDetails = Table.ExpandTableColumn(CustomerJoin, "Customer", {"Segment"}, {"Segment"}),
    GrossSales = Table.AddColumn(CustomerDetails, "GrossSales", each [Quantity] * [UnitPrice], Currency.Type),
    NetSales = Table.AddColumn(GrossSales, "NetSales", each [GrossSales] * (1 - [DiscountPct]), Currency.Type),
    CostOfGoods = Table.AddColumn(NetSales, "CostOfGoods", each [Quantity] * [UnitCost], Currency.Type),
    GrossProfit = Table.AddColumn(CostOfGoods, "GrossProfit", each [NetSales] - [CostOfGoods], Currency.Type)
in
    GrossProfit
