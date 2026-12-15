# Optional AWS lab · local app runs without this

This template has not been applied. Use an isolated AWS account with MFA and a short-lived AWS profile. Obtain cost approval and set a budget alert first. Storage, requests, scans, catalog and monitoring may incur charges. The scan limit is per query, not a spending cap.

In cloud/terraform copy terraform.tfvars.example to terraform.tfvars, choose a globally unique bucket, then run terraform init, terraform validate and terraform plan. Review the private S3 bucket, default encryption, Glue database, CloudWatch-enabled Athena workgroup and S3 read policy. Only run terraform apply with permission. The policy only covers input access. Assign a dedicated analyst role separately with the workgroup, catalog, result-prefix and input permissions it actually needs. Use an independent loader role.

Upload monthly.parquet only to processed/monthly/. Reserve raw/, cleaned/, models/, reports/, logs/ and results/ separately. For larger histories partition by purchase year/month. Point an Athena external table at the monthly prefix using this template, replacing BUCKET.

    CREATE EXTERNAL TABLE retailiq.monthly (
      `month` string, gmv double, orders bigint, aov double,
      late double, rating double, complete boolean)
    STORED AS PARQUET LOCATION 's3://BUCKET/processed/monthly/';

Compare the sum for complete months with the local file. Review bytes scanned in CloudWatch. Keep a local checksum backup. Drop the external table and remove only the lab objects after confirming backups. Review terraform plan -destroy before terraform destroy. Verify removal. Never publish state files. No Lambda, email or SNS resources are deployed.
