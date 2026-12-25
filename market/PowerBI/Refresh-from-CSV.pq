let
    Raw = File.Contents(SourcePath),
    Rows = Csv.Document(Raw, [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Rows, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"customer", type text}, {"scenario", type text}, {"sensitivity", type text}, {"price", type number}, {"market", type number}, {"gap", type number}, {"units", type number}, {"contribution", type number}, {"change", type number}, {"in_range", type number}}, "en-NZ")
in
    Typed