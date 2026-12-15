let
  Source = Csv.Document(File.Contents(ExportFolder & "/Monthly.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"month", type text},{"gmv", type number},{"orders", Int64.Type},{"aov", type number},{"late", type number},{"rating", type number},{"complete", type logical}},"en-US")
in Typed