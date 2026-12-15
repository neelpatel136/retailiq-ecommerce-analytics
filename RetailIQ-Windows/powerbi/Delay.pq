let
  Source = Csv.Document(File.Contents(ExportFolder & "/Delay.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"model", type text},{"cutoff", type text},{"train", Int64.Type},{"test", Int64.Type},{"late_share", type number},{"precision", type number},{"recall", type number},{"f1", type number},{"auc", type number},{"matrix", type text}},"en-US")
in Typed