let
  Source = Csv.Document(File.Contents(ExportFolder & "/Weeks.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"day", type date},{"actual", type number},{"previous_week", type number},{"mean_4", type number},{"exponential", type number}},"en-US")
in Typed