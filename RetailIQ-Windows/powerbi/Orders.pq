let
  Source = Csv.Document(File.Contents(ExportFolder & "/Orders.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Source),
  Typed = Table.TransformColumnTypes(Headers,{{"order_id", type text},{"buyer", type text},{"status", type text},{"city", type text},{"state", type text},{"purchased", type datetime},{"dispatched", type datetime},{"arrived", type datetime},{"promised", type datetime},{"lat", type number},{"lon", type number},{"days", type number},{"processing", type number},{"transit", type number},{"late", type number},{"month", type text},{"day", type date},{"gmv", type number},{"freight", type number},{"units", type number},{"amount", type number},{"rating", type number}},"en-US")
in Typed