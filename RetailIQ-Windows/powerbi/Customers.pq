let
  Source = Csv.Document(File.Contents(ExportFolder & "/Customers.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"buyer", type text},{"first_day", type datetime},{"last_day", type datetime},{"frequency", Int64.Type},{"monetary", type number},{"recency", Int64.Type},{"segment", type text}},"en-US")
in Typed