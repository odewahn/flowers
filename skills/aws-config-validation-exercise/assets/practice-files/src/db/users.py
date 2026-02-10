"""User database operations using DynamoDB"""
import boto3
import uuid
from datetime import datetime

def create_user(user_data):
    """Create a new user in DynamoDB"""
    # ❌ Region hardcoded here too
    dynamodb = boto3.resource('dynamodb', region_name='us-east-1')

    # ❌ Table name hardcoded
    table = dynamodb.Table('users')

    user = {
        'id': str(uuid.uuid4()),
        'email': user_data['email'],
        'created_at': datetime.utcnow().isoformat()
    }

    table.put_item(Item=user)
    return user
