# Use this when possible.
# Query with a GSI is faster & cheaper.

import os

import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
db = boto3.resource("dynamodb", region_name=os.getenv("REGION"))
table = db.Table(os.getenv("DATABASE"))

column_name = os.getenv("INDEX_KEY")
val_o = "Eng"
val_n = "Engineering"

try:
    response = table.query(
        IndexName=os.getenv("INDEX"),
        KeyConditionExpression=boto3.dynamodb.conditions.Key(os.getenv("INDEX_KEY")).eq(
            val_o
        ),
    )

    for item in response.get("Items", []):
        table.update_item(
            Key={
                "PK": item["PK"],
                # 'SK': item['SK'] # If has Sort Key
            },
            UpdateExpression="SET #col = :val",
            ExpressionAttributeNames={"#col": column_name},
            ExpressionAttributeValues={":val": val_n},
        )
except ClientError as e:
    print(f"Error: {e.response['Error']['Message']}")
except KeyError as e:
    print(f"Key Error. Missing: {e}")
