# Practice: AWS Config Validation

This is a practice scenario with intentionally broken AWS configuration.

## The Problems

This code has multiple config issues:
- Hardcoded AWS regions
- No validation of SES email
- No IAM permission checks
- boto3 clients created per-request
- Using Exception instead of ClientError
- Using print() instead of logging
- No type hints

## Your Task

Use AI to create a Config Schema & Validation Contract that fixes these issues.

Follow the exercise guide to:
1. Prompt AI with the right inputs and constraints
2. Validate AI's output against North Star criteria
3. Iterate to improve the output
