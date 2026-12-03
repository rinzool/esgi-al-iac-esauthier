import boto3
import botocore
import json

with open("frankfurt.json", "r") as file:
    config = json.load(file)

PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=config["region"])
s3 = session.client("s3")

username = "ESauthier"

try:
    s3.head_bucket(Bucket=config["bucket_name"])
    print(f"Bucket '{config['bucket_name']}' already exists.")
except botocore.exceptions.ClientError as e:
    error_code = e.response['Error']['Code']
    
    if error_code == '404':
        print(f"Bucket '{config['bucket_name']}' does not exist. Creating it now...")
        s3.create_bucket(
            Bucket=config["bucket_name"],
            CreateBucketConfiguration={
                "LocationConstraint": config["region"],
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
                        "Value": f"{username}"
                    }
                ]
            }
        )
        print(f"Bucket '{config['bucket_name']}' created successfully.")
    elif error_code == '403':
        print(f"Access denied to bucket '{config['bucket_name']}'. You may not have permission to access it.")
    else:
        print(f"Error checking bucket: {e}")

source_code_path = f"./source_code/{config['source_code_file']}"
s3.upload_file(source_code_path, config["bucket_name"], config["source_code_file"])

lambda_client = session.client("lambda")
try:
    lambda_client.get_function(FunctionName=config["function_name"])
    print(f"Lambda function '{config['function_name']}' already exists.")
except lambda_client.exceptions.ResourceNotFoundException:
    print(f"Lambda function '{config['function_name']}' does not exist. Creating it now...")
    lambda_client.create_function(
        FunctionName=config["function_name"],
        Runtime="python3.13",
        Role=config["lambda_role_arn"],
        Handler="lambda_function.lambda_handler",
        Code={
            "S3Bucket": config["bucket_name"],
            "S3Key": config["source_code_file"]
        },
        Tags={
            "school": "esgi",
            "promotion": "al-m2",
            "user": f"{username}"
        }
    )
    print(f"Lambda function '{config['function_name']}' created successfully.")
except:
    print(f"An error occurred while checking or creating the Lambda function '{config['function_name']}'.")