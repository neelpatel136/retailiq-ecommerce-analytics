let
  Source = Csv.Document(File.Contents(ExportFolder & "/Clusters.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"cluster", Int64.Type},{"customers", Int64.Type},{"days", type number},{"orders", type number},{"value", type number}},"en-US")
in Typed