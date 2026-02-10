"""Signup handler - creates user and sends welcome email"""
from src.services.email import send_welcome_email
from src.db.users import create_user

async def handle_signup(request):
    """Handle new user signup"""
    # Create user in DynamoDB
    user = await create_user(request.json)

    # Send welcome email
    email_sent = await send_welcome_email(user['email'])

    return {
        'userId': user['id'],
        'emailSent': email_sent
    }
