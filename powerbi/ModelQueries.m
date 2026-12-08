// Create a text parameter named ProjectRoot containing the local repository folder.
// Paste this expression into a blank query named ModelQueries; disable its load.
let
    Root = Text.TrimEnd(ProjectRoot, {"/", "\"}),
    Manifest = Json.Document(File.Contents(Root & "/data/processed/current.json")),
    RunRoot = Root & "/data/processed/runs/" & Manifest[run_id] & "/",
    ReadCsv = (FileName as text) as table =>
        Table.PromoteHeaders(
            Csv.Document(File.Contents(RunRoot & FileName), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
            [PromoteAllScalars=true]),
    NumberOrNull = (TextValue as nullable text) as nullable number =>
        if TextValue = null or TextValue = "" then null else Number.FromText(TextValue, "en-US"),
    StatementsTyped = Table.TransformColumnTypes(ReadCsv("statements.csv"),
        {{"fiscal_year", Int64.Type}, {"value", type number}, {"period_end", type date}}, "en-US"),
    Statements = Table.SelectRows(StatementsTyped, each not Text.StartsWith([metric], "opening_")),
    Ratios = Table.TransformColumnTypes(
        Table.TransformColumns(ReadCsv("ratios.csv"), {{"value", NumberOrNull, type nullable number}}),
        {{"fiscal_year", Int64.Type}}, "en-US"),
    Forecasts = Table.TransformColumnTypes(
        Table.TransformColumns(ReadCsv("forecasts.csv"), {{"value", NumberOrNull, type nullable number}}),
        {{"fiscal_year", Int64.Type}}, "en-US"),
    MarketData = Table.TransformColumns(ReadCsv("market_data.csv"), {{"value", NumberOrNull, type nullable number}}),
    Years = Table.Sort(Table.Distinct(Table.Combine({
        Table.SelectColumns(Statements, {"fiscal_year"}),
        Table.SelectColumns(Forecasts, {"fiscal_year"})})), {{"fiscal_year", Order.Ascending}}),
    RunStatus = #table({"run_id", "completed_at", "valuation_status"},
        {{Manifest[run_id], Manifest[completed_at], Manifest[valuation_status]}})
in
    [Statements=Statements, Ratios=Ratios, Forecasts=Forecasts,
     MarketData=MarketData, Years=Years, RunStatus=RunStatus]
