import boto3
import json

with open("./configs/config.json", "r") as file:
    global_config = json.load(file)

with open("./configs/frankfurt.json", "r") as file:
    region_config = json.load(file)

session = boto3.Session(profile_name=global_config["profile"], region_name=region_config["region"])
lambda_client = session.client("lambda")

try:
    lambda_client.get_function(FunctionName=region_config["function_name"])    
except lambda_client.exceptions.ResourceNotFoundException:
    print(f"Lambda function '{region_config['function_name']}' does not exist.")
except:
    print(f"An error occurred while checking or creating the Lambda function '{region_config['function_name']}'.")

lambda_client.update_function_configuration(
    FunctionName=region_config["function_name"],
    Runtime=global_config["lambda"]["runtime"],
    Role=region_config["lambda_role_arn"],
    Handler=global_config["lambda"]["handler"],
    Timeout=global_config["lambda"]["timeout"],
)