# Practice Scenario: Welcome Email Feature

## Overview

Your team is building a "send welcome email after signup" feature using AWS SES and Python/boto3.

## Approved Behavior

- Send email to new users immediately after successful signup
- Email contains: welcome message, verify account link
- Must work across dev/staging/prod environments
- Should fail safely if email service is down

## Current Code (With Problems)

### File: src/services/email.py

```python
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

### File: src/handlers/signup.py

```python
from src.services.email import send_welcome_email
from src.db.users import create_user

async def handle_signup(request):
    # Create user in DynamoDB
    user = await create_user(request.json)

    # Send welcome email
    email_sent = await send_welcome_email(user['email'])

    return {'userId': user['id'], 'emailSent': email_sent}
```

## Problems to Find

**Configuration Issues:**
- Hardcoded AWS region → breaks when deploying to other regions
- Source email not configurable → can't change without code deployment
- No validation of required config → silent failures

**AWS-Specific Issues:**
- SES source email not verified in AWS Console
- No IAM role/permission validation
- No check that email is actually verified in SES

**Python/boto3 Issues:**
- boto3 client created per-request (performance issue)
- Using `Exception` instead of `ClientError`
- Using `print()` instead of `logging` module
- No type hints
- No timeout configuration

**Deployment Issues:**
- Works in one AWS account, breaks in others
- No multi-region support
- No environment-specific configuration

## AWS Services Used

- **SES (Simple Email Service)** - sending emails
- **DynamoDB** - user storage
- **IAM** - permissions

## Your Task

Use AI to create a **Config Schema & Validation Contract** that fixes these problems and follows AWS/Python best practices.
