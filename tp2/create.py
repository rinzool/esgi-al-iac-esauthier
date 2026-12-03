import boto3
import botocore
import json

with open("./configs/config.json", "r") as file:
    global_config = json.load(file)

with open("./configs/frankfurt.json", "r") as file:
    region_config = json.load(file)

PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=region_config["region"])
s3 = session.client("s3")

try:
    s3.head_bucket(Bucket=region_config["bucket_name"])
    print(f"Bucket '{region_config['bucket_name']}' already exists.")
except botocore.exceptions.ClientError as e:
    error_code = e.response['Error']['Code']
    
    if error_code == '404':
        print(f"Bucket '{region_config['bucket_name']}' does not exist. Creating it now...")
        s3.create_bucket(
            Bucket=region_config["bucket_name"],
            CreateBucketConfiguration={
                "LocationConstraint": region_config["region"],
                "Tags": global_config["bucket"]["tags"]
            }
        )
        print(f"Bucket '{region_config['bucket_name']}' created successfully.")
    elif error_code == '403':
        print(f"Access denied to bucket '{region_config['bucket_name']}'. You may not have permission to access it.")
    else:
        print(f"Error checking bucket: {e}")

source_code_path = f"./source_code/{region_config['source_code_file']}"
s3.upload_file(source_code_path, region_config["bucket_name"], region_config["source_code_file"])

lambda_client = session.client("lambda")
try:
    lambda_client.get_function(FunctionName=region_config["function_name"])
    print(f"Lambda function '{region_config['function_name']}' already exists.")
except lambda_client.exceptions.ResourceNotFoundException:
    print(f"Lambda function '{region_config['function_name']}' does not exist. Creating it now...")
    lambda_client.create_function(
        FunctionName=region_config["function_name"],
        Runtime=global_config["lambda"]["runtime"],
        Role=region_config["lambda_role_arn"],
        Handler=global_config["lambda"]["handler"],
        Code={
            "S3Bucket": region_config["bucket_name"],
            "S3Key": region_config["source_code_file"]
        },
        Tags=global_config["lambda"]["tags"]
    )
    print(f"Lambda function '{region_config['function_name']}' created successfully.")
except:
    print(f"An error occurred while checking or creating the Lambda function '{region_config['function_name']}'.")