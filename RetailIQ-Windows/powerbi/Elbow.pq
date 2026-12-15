let
  Source = Csv.Document(File.Contents(ExportFolder & "/Elbow.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"k", Int64.Type},{"inertia", type number},{"silhouette", type number}},"en-US")
in Typed