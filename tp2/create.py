import boto3

REGION = "eu-west-3"
PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

bucket_name = "esgi-paris-al-m2-iac-esauthier-tp2"
s3.create_bucket(
    Bucket=bucket_name,
    CreateBucketConfiguration={
        "LocationConstraint": REGION,
        "Tags": [
            {
                "Key": "school",
                "Value": "esgi"
            },
            {
                "Key": "promotion",
                "Value": "al-m2"
            },
            {
                "Key": "user",
                "Value": "ESauthier"
            }
        ]
    }
)

source_code_path = "source_code/source_code_paris.zip"
s3.upload_file(source_code_path, bucket_name, "source_code_paris.zip")