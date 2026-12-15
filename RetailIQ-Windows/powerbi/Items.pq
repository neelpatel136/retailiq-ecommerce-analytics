let
  Source = Csv.Document(File.Contents(ExportFolder & "/Items.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"order_id", type text},{"line", Int64.Type},{"product", type text},{"category", type text},{"seller", type text},{"price", type number},{"freight", type number}},"en-US")
in Typed