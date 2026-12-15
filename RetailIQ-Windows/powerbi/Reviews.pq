let
  Source = Csv.Document(File.Contents(ExportFolder & "/Reviews.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"order_id", type text},{"review_id", type text},{"rating", Int64.Type},{"complaint", type text},{"review_creation_date", type datetime}},"en-US")
in Typed