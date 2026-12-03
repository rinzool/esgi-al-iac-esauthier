import boto3
import botocore

REGION = "eu-west-3"
PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

bucket_name = "esgi-paris-al-m2-iac-esauthier-tp2"
try:
    s3.head_bucket(Bucket=bucket_name)
    print(f"Bucket '{bucket_name}' already exists.")
except botocore.exceptions.ClientError as e:
    error_code = e.response['Error']['Code']
    
    if error_code == '404':
        print(f"Bucket '{bucket_name}' does not exist. Creating it now...")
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
        print(f"Bucket '{bucket_name}' created successfully.")
    elif error_code == '403':
        print(f"Access denied to bucket '{bucket_name}'. You may not have permission to access it.")
    else:
        print(f"Error checking bucket: {e}")

source_code_path = "./source_code/source_code_paris.zip"
s3.upload_file(source_code_path, bucket_name, "source_code_paris.zip")