let
    Source = Csv.Document(
        File.Contents(pDataFolder & "customers.csv"),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(
        Headers,
        {
            {"CustomerID", type text},
            {"Segment", type text},
            {"SignupDate", type date}
        },
        "en-US"
    )
in
    Typed
