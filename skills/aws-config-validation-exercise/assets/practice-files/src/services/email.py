"""Email service using AWS SES - HAS PROBLEMS!"""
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
