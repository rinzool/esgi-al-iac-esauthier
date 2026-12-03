import boto3
import botocore

REGION = "eu-west-3"
PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

username = "ESauthier"
bucket_name = f"esgi-paris-al-m2-iac-{username.lower()}-tp2"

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
                        "Value": f"{username}"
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

lambda_client = session.client("lambda")
function_name = f"EsgiAlM2{username}Tp2Paris"
lambda_role_arn = f"arn:aws:iam::815270442346:role/EsgiAlM2Lambda{username}Paris"

try:
    lambda_client.get_function(FunctionName=function_name)
    print(f"Lambda function '{function_name}' already exists.")
except lambda_client.exceptions.ResourceNotFoundException:
    print(f"Lambda function '{function_name}' does not exist. Creating it now...")
    lambda_client.create_function(
        FunctionName=function_name,
        Runtime="python3.13",
        Role=lambda_role_arn,
        Handler="lambda_function.lambda_handler",
        Code={
            "S3Bucket": bucket_name,
            "S3Key": "source_code_paris.zip"
        },
        Tags={
            "school": "esgi",
            "promotion": "al-m2",
            "user": f"{username}"
        }
    )
    print(f"Lambda function '{function_name}' created successfully.")
except:
    print(f"An error occurred while checking or creating the Lambda function '{function_name}'.")