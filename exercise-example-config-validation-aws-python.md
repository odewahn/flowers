# Exercise Deep Dive: Config Schema & Validation (AWS Python Version)

## The Big Picture

**What is this?** One practice exercise from the AI Flower framework that teaches engineers how to use AI to make AWS configuration safe and environment-proof.

**Why does it matters?** AWS config bugs cause production incidents. This exercise teaches you to catch them before they ship.

**Time commitment:** 20-30 minutes

**What you'll create:** A reusable template for validating AWS config in any Python project

---

## The Problem This Solves

### Before (Common Mistake)

```python
# src/services/email.py
import boto3

def send_welcome_email(to_email):
    # ❌ Region hardcoded
    client = boto3.client('ses', region_name='us-east-1')

    # ❌ Source email hardcoded, not validated
    from_email = "noreply@example.com"

    # ❌ No configuration validation
    try:
        response = client.send_email(
            Source=from_email,
            Destination={'ToAddresses': [to_email]},
            Message={
                'Subject': {'Data': 'Welcome!'},
                'Body': {'Text': {'Data': 'Welcome to our service!'}}
            }
        )
        return True
    except Exception as e:
        # ❌ Fails silently in production if SES not configured
        print(f"Error: {e}")
        return False
```

**Problems:**
- Hardcoded region → breaks when deploying to other regions
- No IAM role validation → silent failures if permissions wrong
- Source email not verified in SES → runtime error in production
- No timeout configuration → hangs indefinitely
- Works in one AWS account, breaks in others

### After (Using This Exercise)

```python
# src/config/__init__.py - Load ONCE at startup
import os
import boto3
from typing import Dict, Any

def load_config() -> Dict[str, Any]:
    config = {
        'aws': {
            'region': os.environ.get('AWS_REGION'),
            'account_id': os.environ.get('AWS_ACCOUNT_ID'),
            'ses': {
                'source_email': os.environ.get('SES_SOURCE_EMAIL'),
                'configuration_set': os.environ.get('SES_CONFIG_SET'),
                'timeout_seconds': int(os.environ.get('SES_TIMEOUT_SECONDS', '10'))
            },
            'dynamodb': {
                'table_name': os.environ.get('DYNAMODB_TABLE_NAME')
            }
        }
    }

    # ✅ VALIDATE before app starts
    validate_aws_config(config)

    # ✅ Verify SES email is actually verified in AWS
    verify_ses_configuration(config)

    return config

def validate_aws_config(config: Dict[str, Any]) -> None:
    """Fail fast if required fields missing"""
    aws_config = config['aws']

    if not aws_config['region']:
        raise ValueError('AWS_REGION is required')

    if not aws_config['ses']['source_email']:
        raise ValueError('SES_SOURCE_EMAIL is required')

    # Validate region format
    valid_regions = ['us-east-1', 'us-east-2', 'us-west-1', 'us-west-2',
                     'eu-west-1', 'eu-central-1']
    if aws_config['region'] not in valid_regions:
        raise ValueError(f"Invalid AWS_REGION: {aws_config['region']}")

    # Validate email format
    import re
    email_regex = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
    if not re.match(email_regex, aws_config['ses']['source_email']):
        raise ValueError('Invalid SES_SOURCE_EMAIL format')

# src/services/email.py - Receive as dependency
class EmailService:
    def __init__(self, config: Dict[str, Any]):
        """✅ Explicit dependency injection"""
        self.config = config['aws']['ses']
        self.client = boto3.client(
            'ses',
            region_name=config['aws']['region'],
            config=boto3.session.Config(
                connect_timeout=self.config['timeout_seconds'],
                read_timeout=self.config['timeout_seconds']
            )
        )

    def send_welcome_email(self, to_email: str) -> Dict[str, Any]:
        """✅ Config is guaranteed valid"""
        response = self.client.send_email(
            Source=self.config['source_email'],
            ConfigurationSetName=self.config['configuration_set'],
            Destination={'ToAddresses': [to_email]},
            Message={
                'Subject': {'Data': 'Welcome!'},
                'Body': {'Text': {'Data': 'Welcome to our service!'}}
            }
        )
        return response
```

**Benefits:**
- Fails fast at startup (not in production)
- Region configurable per environment
- SES email verification checked at startup
- IAM permissions validated before accepting requests
- Same pattern works across all AWS accounts

---

## How the Exercise Works

### Step 1: You Get a Realistic AWS Scenario (2 min)

The skill presents you with actual AWS Python code that has config problems:

```
📦 SCENARIO: Welcome Email Feature (AWS SES + Python)

CODE PROVIDED:
- src/handlers/signup.py (creates user in DynamoDB, sends email)
- src/services/email.py (calls AWS SES using boto3)
- src/db/users.py (DynamoDB operations)

AWS SERVICES USED:
- SES (Simple Email Service) - sending emails
- DynamoDB - user storage
- IAM - permissions

PROBLEMS TO FIND:
- Hardcoded AWS region
- No validation of SES source email
- Missing IAM role assumptions
- Config read in multiple places
- No verification that SES email is verified in AWS
- boto3 client created per-request (performance issue)
```

### Step 2: The Skill Teaches You What "Good" Looks Like (3 min)

**The North Star** (quality bar for AWS + Python):
- ✅ AWS region from config (not hardcoded)
- ✅ Validated at startup (fail-fast)
- ✅ SES source email verified in AWS Console
- ✅ IAM role/permissions validated
- ✅ boto3 clients created once and reused (not per-request)
- ✅ Passed as explicit dependency (not ad-hoc client creation)
- ✅ Timeout configuration explicit
- ✅ No hardcoded account IDs or ARNs

This is what you're aiming for.

### Step 3: The Skill Helps You Craft an AWS Python-Aware AI Prompt (5 min)

Instead of just "AI, fix this boto3 config," the skill teaches you to prompt with Python-specific constraints:

```
GOOD PROMPT (Generated by the skill):

Analyze this AWS SES email service code (Python/boto3) and create a
Config Schema & Validation Contract.

PROVIDED CODE:
- src/services/email.py (uses boto3 for SES)
- AWS services: SES, DynamoDB
- Python 3.9+, boto3 library
- Deployment: multiple AWS accounts (dev, staging, prod)

OUTPUT SECTIONS REQUIRED:
1. Config Schema
   - AWS region (required, validated against valid regions)
   - SES source email (required, email format)
   - SES configuration set (optional)
   - Timeout settings (boto3 Config object)
   - Account ID (for cross-account scenarios)

2. Validation Rules
   - What fails fast at startup? (raise ValueError vs Exception)
   - What AWS validations to run? (SES email verified?)
   - Safe defaults vs required fields
   - Type hints for config dictionary

3. Loading Strategy
   - Where to initialize boto3 clients? (startup vs per-request)
   - How to pass config to services? (dependency injection)
   - When to validate IAM permissions?
   - How to handle boto3 session vs client?

4. Python/boto3-Specific Anti-Patterns Found
   - Hardcoded regions (cite line numbers)
   - boto3 client created per-request (performance issue)
   - No exception handling for ClientError
   - Missing type hints for config
   - No SES verification check
   - Using print() instead of logging

CONSTRAINT: Do not guess.
- Cite specific code (file/line) for all claims
- Mark unknowns explicitly
- If suggesting Python defaults, explain why they're safe
- Consider multi-account/multi-region deployment
- Use Python type hints in examples
```

**Why this matters:** Python/boto3 has specific patterns (session vs client, ClientError handling, type hints). You're learning to catch these proactively.

### Step 4: AI Responds, Skill Validates Against AWS Python North Star (5 min)

AI generates a Python AWS config schema. The skill automatically checks it:

```
⭐ NORTH STAR VALIDATION (AWS Python-Specific):

✅ Config schema has AWS region field
✅ Validation rules defined with proper exceptions
⚠️  Missing: Type hints for config dictionary
⚠️  Missing: boto3 session vs client guidance
⚠️  Missing: SES verification check at startup
❌ Anti-patterns section incomplete (boto3 client per-request not flagged)
❌ Using print() instead of logging module

SCORE: 5/10

💡 PYTHON/BOTO3-SPECIFIC IMPROVEMENTS NEEDED:

1. TYPE SAFETY:
   - Add type hints (Dict[str, Any], TypedDict)
   - Return types for validation functions
   - Config class vs dictionary?

2. BOTO3 CLIENT MANAGEMENT:
   - boto3 client created per-request (line 4) - performance issue
   - Should create once at startup
   - Session vs client clarification needed

3. EXCEPTION HANDLING:
   - Should catch boto3 ClientError specifically
   - Should use logging module, not print()

4. STARTUP VALIDATION MISSING:
   - Should verify SES source email is verified in AWS
   - Should validate IAM permissions before accepting traffic
```

**You learn:** Python/boto3 configuration has specific patterns (type hints, ClientError, session management). AI needs to check ALL of them.

### Step 5: You Iterate to Improve (Python-Focused) (5 min)

The skill suggests a Python-specific follow-up prompt:

```
FOLLOW-UP PROMPT:

Improve the Python/boto3 configuration:

1. Add type safety:
   - Use type hints (typing.Dict, TypedDict)
   - Define config structure as TypedDict
   - Return types for all functions

2. Fix boto3 client management:
   - Where should clients be created? (startup vs per-request)
   - Session vs client - which to use when?
   - How to reuse clients efficiently?

3. Add proper exception handling:
   - Catch botocore.exceptions.ClientError
   - Use logging module instead of print()
   - Specific error codes (SES, DynamoDB)

4. Add startup validation:
   - Verify SES email using get_identity_verification_attributes()
   - Test IAM permissions at startup
   - Validate DynamoDB table exists

Provide Python code examples with type hints.
```

AI responds with Python-aware improvements. New validation:

```
⭐ NORTH STAR VALIDATION (Round 2):

✅ Config schema complete with TypedDict
✅ Validation rules defined with proper exceptions
✅ boto3 client created once (startup pattern)
✅ Type hints throughout
✅ SES verification check using boto3
✅ IAM permission validation
✅ ClientError exception handling
✅ logging module used correctly
✅ Anti-patterns identified with line numbers

SCORE: 10/10 🎉

You've created a Python/boto3 North Star-aligned config schema!
```

### Step 6: You Get Python-Ready Reusable Artifacts (2 min)

The skill generates Python-specific templates you can use on real projects:

**Artifact 1: Python AWS Config Schema with Type Hints**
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

# src/config/__init__.py
import os
import re
import logging
from typing import Dict, Any
from .types import Config, AWSConfig, SESConfig, DynamoDBConfig

logger = logging.getLogger(__name__)

VALID_AWS_REGIONS = [
    'us-east-1', 'us-east-2', 'us-west-1', 'us-west-2',
    'eu-west-1', 'eu-west-2', 'eu-central-1',
    'ap-southeast-1', 'ap-southeast-2', 'ap-northeast-1'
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
                'endpoint_url': os.environ.get('DYNAMODB_ENDPOINT_URL')  # For local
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

    if not aws['account_id']:
        raise ValueError('AWS_ACCOUNT_ID environment variable is required')

    if not aws['ses']['source_email']:
        raise ValueError('SES_SOURCE_EMAIL environment variable is required')

    if not aws['dynamodb']['table_name']:
        raise ValueError('DYNAMODB_TABLE_NAME environment variable is required')

    # Validate region
    if aws['region'] not in VALID_AWS_REGIONS:
        raise ValueError(
            f"Invalid AWS_REGION: {aws['region']}. "
            f"Must be one of: {', '.join(VALID_AWS_REGIONS)}"
        )

    # Validate account ID format
    if not re.match(r'^\d{12}$', aws['account_id']):
        raise ValueError(
            f"Invalid AWS_ACCOUNT_ID: {aws['account_id']}. "
            "Must be 12-digit account ID"
        )

    # Validate email format
    email_pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
    if not re.match(email_pattern, aws['ses']['source_email']):
        raise ValueError(
            f"Invalid SES_SOURCE_EMAIL format: {aws['ses']['source_email']}"
        )

    # Validate timeout range
    timeout = aws['ses']['timeout_seconds']
    if not (1 <= timeout <= 30):
        raise ValueError(
            f"Invalid SES_TIMEOUT_SECONDS: {timeout}. Must be between 1 and 30"
        )

    logger.info("Configuration validation passed")
```

**Artifact 2: Python AWS Startup Validation Script**
```python
# src/config/aws_validation.py
import boto3
import logging
from botocore.exceptions import ClientError
from typing import Dict, Any

logger = logging.getLogger(__name__)

def validate_aws_configuration(config: Dict[str, Any]) -> None:
    """
    Validate AWS configuration against actual AWS state.
    Runs at application startup before accepting traffic.

    Raises:
        ValueError: If any validation fails
    """
    logger.info('🔍 Validating AWS configuration...')

    aws_config = config['aws']
    region = aws_config['region']

    # Create boto3 session
    session = boto3.Session(region_name=region)

    # 1. Verify SES source email is verified in AWS
    _validate_ses_email(session, aws_config['ses']['source_email'])

    # 2. Verify DynamoDB table exists
    _validate_dynamodb_table(session, aws_config['dynamodb']['table_name'])

    # 3. Test IAM permissions
    _validate_iam_permissions(session, aws_config['ses'])

    logger.info('✅ All AWS validations passed')

def _validate_ses_email(session: boto3.Session, source_email: str) -> None:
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
                f"Please verify in SES Console for region {session.region_name}"
            )

        logger.info(f"✅ SES source email verified: {source_email}")

    except ClientError as e:
        error_code = e.response['Error']['Code']
        raise ValueError(
            f"SES validation failed ({error_code}): {e.response['Error']['Message']}"
        )

def _validate_dynamodb_table(session: boto3.Session, table_name: str) -> None:
    """Verify DynamoDB table exists in current region"""
    dynamodb_client = session.client('dynamodb')

    try:
        response = dynamodb_client.describe_table(TableName=table_name)
        status = response['Table']['TableStatus']

        if status != 'ACTIVE':
            raise ValueError(
                f"DynamoDB table '{table_name}' exists but status is {status}, "
                "not ACTIVE"
            )

        logger.info(f"✅ DynamoDB table exists and is active: {table_name}")

    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'ResourceNotFoundException':
            raise ValueError(
                f"DynamoDB table '{table_name}' not found in region "
                f"{session.region_name}"
            )
        raise ValueError(
            f"DynamoDB validation failed ({error_code}): "
            f"{e.response['Error']['Message']}"
        )

def _validate_iam_permissions(session: boto3.Session, ses_config: Dict[str, Any]) -> None:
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
                'Body': {
                    'Text': {
                        'Data': 'This is a startup validation test. Safe to ignore.'
                    }
                }
            }
        )

        logger.info('✅ IAM permissions valid (test email sent successfully)')

    except ClientError as e:
        error_code = e.response['Error']['Code']

        if error_code == 'AccessDenied':
            raise ValueError(
                "IAM role is missing 'ses:SendEmail' permission. "
                "Please update IAM role policy."
            )
        elif error_code == 'MessageRejected':
            raise ValueError(
                f"SES rejected message. Email '{source_email}' may not be verified "
                "or account may be in sandbox mode."
            )

        raise ValueError(
            f"IAM permission validation failed ({error_code}): "
            f"{e.response['Error']['Message']}"
        )
```

**Artifact 3: Python boto3 Client Factory Pattern**
```python
# src/aws/clients.py
import boto3
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

class AWSClients:
    """
    Factory for creating and reusing boto3 clients.
    Create once at startup, reuse throughout application lifecycle.
    """

    def __init__(self, config: Dict[str, Any]):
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
        self._dynamodb_resource = self._session.resource('dynamodb')

        logger.info(f"✅ AWS clients initialized for region: {self.region}")

    @property
    def ses(self):
        """Get SES client (reused instance)"""
        return self._ses_client

    @property
    def dynamodb(self):
        """Get DynamoDB client (reused instance)"""
        return self._dynamodb_client

    @property
    def dynamodb_resource(self):
        """Get DynamoDB resource (reused instance)"""
        return self._dynamodb_resource

# Usage in application
# src/main.py
from src.config import load_config
from src.config.aws_validation import validate_aws_configuration
from src.aws.clients import AWSClients
from src.services.email import EmailService

# At startup
config = load_config()
validate_aws_configuration(config)
aws_clients = AWSClients(config)

# Inject into services
email_service = EmailService(config, aws_clients.ses)
```

**Artifact 4: Python Service with Dependency Injection**
```python
# src/services/email.py
import logging
from typing import Dict, Any, Optional
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)

class EmailService:
    """
    Email service using AWS SES.
    Receives configuration and boto3 client via dependency injection.
    """

    def __init__(self, config: Dict[str, Any], ses_client):
        """
        Initialize email service.

        Args:
            config: Application configuration dictionary
            ses_client: boto3 SES client (pre-configured)
        """
        self.config = config['aws']['ses']
        self.client = ses_client
        logger.info("EmailService initialized")

    def send_welcome_email(self, to_email: str) -> Dict[str, Any]:
        """
        Send welcome email to new user.

        Args:
            to_email: Recipient email address

        Returns:
            SES response dictionary

        Raises:
            ClientError: If SES API call fails
        """
        try:
            response = self.client.send_email(
                Source=self.config['source_email'],
                ConfigurationSetName=self.config.get('configuration_set'),
                Destination={'ToAddresses': [to_email]},
                Message={
                    'Subject': {'Data': 'Welcome!'},
                    'Body': {
                        'Text': {'Data': 'Welcome to our service!'}
                    }
                }
            )

            logger.info(
                f"Welcome email sent to {to_email}. "
                f"MessageId: {response['MessageId']}"
            )
            return response

        except ClientError as e:
            error_code = e.response['Error']['Code']
            error_msg = e.response['Error']['Message']

            logger.error(
                f"Failed to send email to {to_email}. "
                f"Error: {error_code} - {error_msg}"
            )

            # Re-raise for caller to handle
            raise
```

**Artifact 5: Python Anti-Pattern Checklist**
```markdown
PYTHON/BOTO3 AWS CONFIG ANTI-PATTERNS TO AVOID:

□ Creating boto3 clients per-request (use singleton/factory pattern)
□ Using print() instead of logging module
□ No type hints for config dictionaries
□ Not catching botocore.exceptions.ClientError specifically
□ Hardcoded AWS regions
□ Hardcoded account IDs or ARNs
□ Not validating SES email verification at startup
□ Not testing IAM permissions at startup
□ Using dict instead of TypedDict for config
□ Creating boto3.Session per-request
□ Not configuring timeouts in boto3.session.Config
□ Reading os.environ in service classes (should be in config)
□ Not handling specific AWS error codes (MessageRejected, AccessDenied)
□ Missing DynamoDB table existence check at startup

PYTHON/BOTO3 BEST PRACTICES TO ADD:

✓ Use TypedDict for config structure
✓ Create boto3 clients once at startup (factory pattern)
✓ Use logging module with proper levels
✓ Type hints throughout (mypy compatible)
✓ Catch ClientError and check error_code
✓ Validate SES email verification (get_identity_verification_attributes)
✓ Test IAM permissions at startup
✓ Configure timeouts in boto3.session.Config
✓ Use dependency injection for clients
✓ Separate config loading from validation
✓ Use constants for valid regions/error codes
```

**Artifact 6: Environment-Specific Config Example**
```bash
# .env.dev
AWS_REGION=us-east-1
AWS_ACCOUNT_ID=123456789012
SES_SOURCE_EMAIL=dev-noreply@example.com
SES_CONFIG_SET=dev-email-tracking
SES_TIMEOUT_SECONDS=10
DYNAMODB_TABLE_NAME=users-dev
DYNAMODB_ENDPOINT_URL=http://localhost:8000  # For local DynamoDB

# .env.staging
AWS_REGION=us-west-2
AWS_ACCOUNT_ID=123456789012
SES_SOURCE_EMAIL=staging-noreply@example.com
SES_CONFIG_SET=staging-email-tracking
SES_TIMEOUT_SECONDS=10
DYNAMODB_TABLE_NAME=users-staging
# DYNAMODB_ENDPOINT_URL not set (use real DynamoDB)

# .env.prod
AWS_REGION=us-east-1
AWS_ACCOUNT_ID=987654321098
SES_SOURCE_EMAIL=noreply@example.com
SES_CONFIG_SET=prod-email-tracking
SES_TIMEOUT_SECONDS=15
DYNAMODB_TABLE_NAME=users-prod
```

**Artifact 7: pytest Test Example**
```python
# tests/test_config.py
import pytest
import os
from src.config import load_config, validate_config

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

def test_config_loads_from_environment(monkeypatch):
    """Test that config loads correctly from environment variables"""
    monkeypatch.setenv('AWS_REGION', 'us-east-1')
    monkeypatch.setenv('AWS_ACCOUNT_ID', '123456789012')
    monkeypatch.setenv('SES_SOURCE_EMAIL', 'test@example.com')
    monkeypatch.setenv('DYNAMODB_TABLE_NAME', 'test-table')

    config = load_config()

    assert config['aws']['region'] == 'us-east-1'
    assert config['aws']['ses']['source_email'] == 'test@example.com'
```

---

## What You Actually Learn (Python Edition)

### Immediate Python/boto3 Skills
1. How to validate AWS configuration at startup using boto3
2. How to check SES email verification programmatically with boto3
3. How to test IAM permissions before production traffic
4. How to structure multi-region/multi-account config with TypedDict
5. How to avoid common boto3 anti-patterns (client per-request)
6. How to use logging instead of print()
7. How to handle ClientError properly

### Deeper Python/AWS Understanding
1. **Why boto3 client reuse matters:** Connection pooling and performance
2. **Why TypedDict matters:** Type safety for config dictionaries
3. **Why ClientError matters:** Specific error code handling (AccessDenied vs MessageRejected)
4. **Why logging matters:** Structured logging for production
5. **Why startup checks matter:** Catch AWS misconfig before traffic
6. **Why dependency injection matters:** Testability and separation of concerns

### Python-Specific Patterns You Can Reuse
- TypedDict for type-safe config
- Factory pattern for boto3 clients
- Dependency injection for testability
- pytest fixtures for AWS testing
- Structured logging with logger
- Exception handling with specific error codes

---

## Try It Yourself: Python Quick Version

**If you want to practice this RIGHT NOW with Python/boto3**, here's the minimal version:

### 1. Copy this Python code (the "before" example)
```python
import boto3

def send_welcome_email(to_email):
    client = boto3.client('ses', region_name='us-east-1')
    from_email = "noreply@example.com"

    try:
        response = client.send_email(
            Source=from_email,
            Destination={'ToAddresses': [to_email]},
            Message={
                'Subject': {'Data': 'Welcome!'},
                'Body': {'Text': {'Data': 'Welcome to our service!'}}
            }
        )
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False
```

### 2. Ask AI this Python-specific prompt
```
Analyze this AWS SES email code (Python/boto3) and create a
Config Schema & Validation Contract.

CODE:
[paste the code above]

AWS/PYTHON CONTEXT:
- Uses boto3 library
- Python 3.9+
- Deploys to multiple AWS accounts (dev, staging, prod)
- Multiple regions (us-east-1, us-west-2)

OUTPUT (4 sections required):
1. Config Schema (with TypedDict type hints)
   - AWS region (validated against valid regions)
   - SES source email (must be verified in SES)
   - Timeout configuration (boto3 Config object)
   - Account ID for cross-account scenarios

2. Validation Rules
   - What fails fast at startup? (raise ValueError)
   - How to verify SES email using boto3?
   - How to test IAM permissions?
   - Type hints for all functions

3. Loading Strategy
   - Where to create boto3 clients? (once at startup)
   - How to pass config to email service? (dependency injection)
   - When to run AWS validations?
   - Session vs client in boto3?

4. Python/boto3 Anti-Patterns Found
   - Hardcoded region (cite line number)
   - boto3 client created per-request (performance issue)
   - Using Exception instead of ClientError
   - Using print() instead of logging
   - No type hints
   - No SES verification check

CONSTRAINT: Do not guess.
- Cite specific lines
- Mark unknowns
- Use Python type hints in examples
- Show proper exception handling
```

### 3. Check AI's output against these Python criteria
- [ ] Did it use TypedDict for config structure?
- [ ] Did it suggest boto3 client reuse (not per-request)?
- [ ] Did it use logging module instead of print()?
- [ ] Did it catch ClientError specifically (not Exception)?
- [ ] Did it include type hints for functions?
- [ ] Did it suggest SES verification check using boto3?
- [ ] Did it suggest IAM permission testing?

### 4. If missing Python-specific items, ask follow-up
```
Your output is missing Python/boto3-specific patterns:
1. Add TypedDict for type-safe config structure
2. Show boto3 client factory pattern (create once, reuse)
3. Use logging module instead of print()
4. Catch ClientError and check error_code
5. Add type hints to all functions

Please provide Python code examples with these improvements.
```

**That's it!** You've just done the Python/boto3 version of the exercise.

---

## Python-Specific Questions This Exercise Answers

❓ "Should I create boto3 clients per-request or once at startup?"
→ Once at startup (connection pooling, performance). Use factory pattern.

❓ "How do I validate SES email verification with boto3?"
→ Use `client.get_identity_verification_attributes(Identities=[email])`

❓ "Should I use boto3 Session or Client?"
→ Session at startup, create clients from session. Reuse clients.

❓ "How do I handle boto3 errors properly?"
→ Catch `botocore.exceptions.ClientError`, check `error_code`

❓ "Should I use dict or TypedDict for config?"
→ TypedDict for type safety and IDE autocomplete

❓ "How do I configure timeouts in boto3?"
→ Use `boto3.session.Config(connect_timeout=X, read_timeout=Y)`

---

## Real-World Python/AWS Scenario

**Before this exercise:**
```python
# Works in dev
client = boto3.client('ses', region_name='us-east-1')
# [Deploys to staging]
# ❌ Fails - SES email not verified in staging account
# ❌ No error logging, just prints to console
# ❌ Creates new client for every request (slow)
```

**After this exercise:**
```python
# At startup
config = load_config()  # ✅ Type-checked with TypedDict
validate_aws_configuration(config)  # ✅ Checks SES verification
aws_clients = AWSClients(config)  # ✅ Creates clients once

# In service (dependency injection)
email_service = EmailService(config, aws_clients.ses)

# ✅ Fails fast at startup if misconfigured
# ✅ Proper logging throughout
# ✅ Client reused for all requests
```

---

**Bottom line:** This Python/boto3-focused exercise teaches you to validate AWS configuration with **type safety**, **proper exception handling**, and **efficient client management**. You learn to catch region mismatches, unverified SES emails, and IAM permission issues **before production**, using Python best practices.

That's the AI Flower framework applied to Python/AWS engineering.
