resource "aws_s3_bucket" "data" {
  bucket = var.bucket
  force_destroy = false
}
resource "aws_s3_bucket_public_access_block" "private" {
  bucket = aws_s3_bucket.data.id
  block_public_acls = true
  block_public_policy = true
  ignore_public_acls = true
  restrict_public_buckets = true
}
resource "aws_s3_bucket_server_side_encryption_configuration" "encrypted" {
  bucket = aws_s3_bucket.data.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}
resource "aws_glue_catalog_database" "catalog" {
  name = "retailiq"
}
resource "aws_athena_workgroup" "analysts" {
  name = "retailiq"
  configuration {
    enforce_workgroup_configuration = true
    bytes_scanned_cutoff_per_query = 100000000
    publish_cloudwatch_metrics_enabled = true
    result_configuration {
      output_location = "s3://${var.bucket}/results/"
      encryption_configuration {
        encryption_option = "SSE_S3"
      }
    }
  }
}
resource "aws_iam_policy" "input" {
  name = "RetailIQReadMonthly"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      { Effect = "Allow", Action = ["s3:GetObject"], Resource = ["${aws_s3_bucket.data.arn}/processed/monthly/*"] },
      { Effect = "Allow", Action = ["s3:ListBucket"], Resource = [aws_s3_bucket.data.arn], Condition = { StringLike = { "s3:prefix" = ["processed/monthly/*"] } } }
    ]
  })
}
