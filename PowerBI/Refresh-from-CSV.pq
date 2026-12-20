let
    Raw = File.Contents(SourcePath),
    Rows = Csv.Document(Raw, [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Rows, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"customer", type text}, {"channel", type text}, {"visits", Int64.Type}, {"units", Int64.Type}, {"gross", type number}, {"discount", type number}, {"goods", type number}, {"freight", type number}, {"support", type number}, {"revenue", type number}, {"direct_cost", type number}, {"contribution", type number}, {"margin", type number}}, "en-NZ")
in
    Typed