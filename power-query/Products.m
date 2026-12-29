let
    Source = Csv.Document(
        File.Contents(pDataFolder & "products.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(
        Headers,
        {
            {"ProductID", type text},
            {"ProductName", type text},
            {"Category", type text},
            {"UnitPrice", Currency.Type},
            {"UnitCost", Currency.Type}
        },
        "en-US"
    )
in
    Typed
