# Reusable Artifacts

These are the templates and code examples that users should create during the exercise. Present these at the end as takeaways.

## Artifact 1: Config Schema Template (TypedDict)

```python
# src/config/types.py
from typing import TypedDict, Optional

class SESConfig(TypedDict):
    source_email: str
    configuration_set: Optional[str]
    timeout_seconds: int

class DynamoDBConfig(TypedDict):
    table_name: str
    endpoint_url: Optional[str]  # For local testing

class AWSConfig(TypedDict):
    region: str
    account_id: str
    ses: SESConfig
    dynamodb: DynamoDBConfig

class Config(TypedDict):
    aws: AWSConfig
```

## Artifact 2: Config Loading & Validation

```python
# src/config/__init__.py
import os
import re
import logging
from typing import Dict, Any
from .types import Config

logger = logging.getLogger(__name__)

VALID_AWS_REGIONS = [
    'us-east-1', 'us-east-2', 'us-west-1', 'us-west-2',
    'eu-west-1', 'eu-west-2', 'eu-central-1'
]

def load_config() -> Config:
    """Load and validate AWS configuration at startup"""
    config: Config = {
        'aws': {
            'region': os.environ.get('AWS_REGION', ''),
            'account_id': os.environ.get('AWS_ACCOUNT_ID', ''),
            'ses': {
                'source_email': os.environ.get('SES_SOURCE_EMAIL', ''),
                'configuration_set': os.environ.get('SES_CONFIG_SET'),
                'timeout_seconds': int(os.environ.get('SES_TIMEOUT_SECONDS', '10'))
            },
            'dynamodb': {
                'table_name': os.environ.get('DYNAMODB_TABLE_NAME', ''),
                'endpoint_url': os.environ.get('DYNAMODB_ENDPOINT_URL')
            }
        }
    }

    validate_config(config)
    return config

def validate_config(config: Config) -> None:
    """Validate configuration with fail-fast approach"""
    aws = config['aws']

    # Validate required fields
    if not aws['region']:
        raise ValueError('AWS_REGION environment variable is required')

    if not aws['ses']['source_email']:
        raise ValueError('SES_SOURCE_EMAIL environment variable is required')

    # Validate region
    if aws['region'] not in VALID_AWS_REGIONS:
        raise ValueError(f"Invalid AWS_REGION: {aws['region']}")

    # Validate email format
    email_pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
    if not re.match(email_pattern, aws['ses']['source_email']):
        raise ValueError(f"Invalid SES_SOURCE_EMAIL format")

    # Validate account ID format
    if not re.match(r'^\d{12}$', aws['account_id']):
        raise ValueError("AWS_ACCOUNT_ID must be 12-digit account ID")

    logger.info("Configuration validation passed")
```

## Artifact 3: AWS Validation Script

```python
# src/config/aws_validation.py
import boto3
import logging
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)

def validate_aws_configuration(config):
    """Validate AWS configuration against actual AWS state"""
    logger.info('🔍 Validating AWS configuration...')

    aws_config = config['aws']
    region = aws_config['region']
    session = boto3.Session(region_name=region)

    # 1. Verify SES source email is verified
    _validate_ses_email(session, aws_config['ses']['source_email'])

    # 2. Verify DynamoDB table exists
    _validate_dynamodb_table(session, aws_config['dynamodb']['table_name'])

    # 3. Test IAM permissions
    _validate_iam_permissions(session, aws_config['ses'])

    logger.info('✅ All AWS validations passed')

def _validate_ses_email(session, source_email):
    """Verify SES source email is verified in AWS Console"""
    ses_client = session.client('ses')

    try:
        response = ses_client.get_identity_verification_attributes(
            Identities=[source_email]
        )

        attrs = response.get('VerificationAttributes', {})
        status = attrs.get(source_email, {}).get('VerificationStatus')

        if status != 'Success':
            raise ValueError(
                f"SES source email '{source_email}' is not verified in AWS. "
                f"Status: {status or 'NOT_FOUND'}. "
                f"Please verify in SES Console."
            )

        logger.info(f"✅ SES source email verified: {source_email}")

    except ClientError as e:
        error_code = e.response['Error']['Code']
        raise ValueError(f"SES validation failed ({error_code})")

def _validate_dynamodb_table(session, table_name):
    """Verify DynamoDB table exists"""
    dynamodb_client = session.client('dynamodb')

    try:
        response = dynamodb_client.describe_table(TableName=table_name)
        status = response['Table']['TableStatus']

        if status != 'ACTIVE':
            raise ValueError(f"DynamoDB table '{table_name}' is {status}, not ACTIVE")

        logger.info(f"✅ DynamoDB table exists: {table_name}")

    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'ResourceNotFoundException':
            raise ValueError(f"DynamoDB table '{table_name}' not found")
        raise

def _validate_iam_permissions(session, ses_config):
    """Test IAM permissions by sending test email"""
    ses_client = session.client('ses')
    source_email = ses_config['source_email']

    try:
        # Send test email to ourselves
        ses_client.send_email(
            Source=source_email,
            Destination={'ToAddresses': [source_email]},
            Message={
                'Subject': {'Data': '[STARTUP TEST] IAM Permission Check'},
                'Body': {'Text': {'Data': 'Startup validation test. Safe to ignore.'}}
            }
        )

        logger.info('✅ IAM permissions valid')

    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'AccessDenied':
            raise ValueError("IAM role missing 'ses:SendEmail' permission")
        raise
```

## Artifact 4: boto3 Client Factory

```python
# src/aws/clients.py
import boto3
import logging

logger = logging.getLogger(__name__)

class AWSClients:
    """Factory for creating and reusing boto3 clients"""

    def __init__(self, config):
        self.config = config['aws']
        self.region = self.config['region']

        # Create session once
        self._session = boto3.Session(region_name=self.region)

        # Create clients once with timeout configuration
        timeout_config = boto3.session.Config(
            connect_timeout=self.config['ses']['timeout_seconds'],
            read_timeout=self.config['ses']['timeout_seconds'],
            retries={'max_attempts': 3, 'mode': 'standard'}
        )

        self._ses_client = self._session.client('ses', config=timeout_config)
        self._dynamodb_client = self._session.client('dynamodb')

        logger.info(f"✅ AWS clients initialized for region: {self.region}")

    @property
    def ses(self):
        """Get SES client (reused instance)"""
        return self._ses_client

    @property
    def dynamodb(self):
        """Get DynamoDB client (reused instance)"""
        return self._dynamodb_client
```

## Artifact 5: Email Service with Dependency Injection

```python
# src/services/email.py
import logging
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)

class EmailService:
    """Email service using AWS SES"""

    def __init__(self, config, ses_client):
        """Initialize with config and boto3 SES client"""
        self.config = config['aws']['ses']
        self.client = ses_client
        logger.info("EmailService initialized")

    def send_welcome_email(self, to_email: str):
        """Send welcome email to new user"""
        try:
            response = self.client.send_email(
                Source=self.config['source_email'],
                ConfigurationSetName=self.config.get('configuration_set'),
                Destination={'ToAddresses': [to_email]},
                Message={
                    'Subject': {'Data': 'Welcome!'},
                    'Body': {'Text': {'Data': 'Welcome to our service!'}}
                }
            )

            logger.info(f"Welcome email sent to {to_email}. "
                       f"MessageId: {response['MessageId']}")
            return response

        except ClientError as e:
            error_code = e.response['Error']['Code']
            error_msg = e.response['Error']['Message']

            logger.error(f"Failed to send email to {to_email}. "
                        f"Error: {error_code} - {error_msg}")
            raise
```

## Artifact 6: Anti-Pattern Checklist

```markdown
PYTHON/BOTO3 AWS CONFIG ANTI-PATTERNS TO AVOID:

□ Creating boto3 clients per-request (use factory pattern)
□ Using print() instead of logging module
□ No type hints for config dictionaries
□ Not catching botocore.exceptions.ClientError specifically
□ Hardcoded AWS regions
□ Not validating SES email verification at startup
□ Not testing IAM permissions at startup
□ Using dict instead of TypedDict for config
□ Not configuring timeouts in boto3.session.Config
□ Reading os.environ in service classes (should be in config)
□ Not handling specific AWS error codes
□ Missing DynamoDB table existence check

BEST PRACTICES TO ADD:

✓ Use TypedDict for config structure
✓ Create boto3 clients once at startup (factory pattern)
✓ Use logging module with proper levels
✓ Type hints throughout
✓ Catch ClientError and check error_code
✓ Validate SES email verification
✓ Test IAM permissions at startup
✓ Configure timeouts
✓ Use dependency injection for clients
```

## Artifact 7: Environment Config Example

```bash
# .env.dev
AWS_REGION=us-east-1
AWS_ACCOUNT_ID=123456789012
SES_SOURCE_EMAIL=dev-noreply@example.com
SES_CONFIG_SET=dev-email-tracking
SES_TIMEOUT_SECONDS=10
DYNAMODB_TABLE_NAME=users-dev
DYNAMODB_ENDPOINT_URL=http://localhost:8000  # Local DynamoDB

# .env.prod
AWS_REGION=us-east-1
AWS_ACCOUNT_ID=987654321098
SES_SOURCE_EMAIL=noreply@example.com
SES_CONFIG_SET=prod-email-tracking
SES_TIMEOUT_SECONDS=15
DYNAMODB_TABLE_NAME=users-prod
```

## Artifact 8: pytest Test Example

```python
# tests/test_config.py
import pytest
from src.config import validate_config

def test_config_validation_missing_region():
    """Test that missing AWS_REGION raises ValueError"""
    config = {
        'aws': {
            'region': '',  # Missing
            'account_id': '123456789012',
            'ses': {'source_email': 'test@example.com', 'timeout_seconds': 10},
            'dynamodb': {'table_name': 'test-table'}
        }
    }

    with pytest.raises(ValueError, match='AWS_REGION'):
        validate_config(config)

def test_config_validation_invalid_email():
    """Test that invalid email format raises ValueError"""
    config = {
        'aws': {
            'region': 'us-east-1',
            'account_id': '123456789012',
            'ses': {'source_email': 'not-an-email', 'timeout_seconds': 10},
            'dynamodb': {'table_name': 'test-table'}
        }
    }

    with pytest.raises(ValueError, match='Invalid SES_SOURCE_EMAIL'):
        validate_config(config)
```

## Usage Example

```python
# src/main.py
from src.config import load_config
from src.config.aws_validation import validate_aws_configuration
from src.aws.clients import AWSClients
from src.services.email import EmailService

# At startup
config = load_config()  # ✅ Type-checked with TypedDict
validate_aws_configuration(config)  # ✅ Checks actual AWS state
aws_clients = AWSClients(config)  # ✅ Creates clients once

# Inject into services
email_service = EmailService(config, aws_clients.ses)

# Use in handlers
async def handle_signup(request):
    user = await create_user(request.json)
    await email_service.send_welcome_email(user['email'])
    return {'userId': user['id']}
```
