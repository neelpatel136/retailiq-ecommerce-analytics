let
  Source = Csv.Document(File.Contents(ExportFolder & "/Payments.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"order_id", type text},{"seq", Int64.Type},{"method", type text},{"installments", Int64.Type},{"amount", type number}},"en-US")
in Typed