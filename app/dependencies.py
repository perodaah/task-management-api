import boto3
from functools import lru_cache
from fastapi import Depends
from app.config import get_settings, Settings


@lru_cache
def _get_dynamodb_resource(
    region: str,
    access_key: str,
    secret_key: str, 
    endpoint_url: str | None,
):
    return boto3.resource (
        "dynamodb",
        region_name=region,
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        endpoint_url=endpoint_url,
    )
    
def get_dynamo_resource(setting: Settings = Depemds(get_settings)):
    return _get_dynamodb_resource(
        region=settings.AWS_REGION,
        access_key=settings.AWS_ACCESS_KEY_ID,
        secret_key=settings.AWS_SECRET_ACCESS_KEY,
        endpoint_url=settings.DYNAMODB_ENDPOINT_URL,
    )
    
def get_table(dynamodb=Depends(get_dynamodb_resource), settings: Settings = Depends(get_settings)):
    return dynamodb.Table(settings.DYNAMODB_TABLE_NAME)