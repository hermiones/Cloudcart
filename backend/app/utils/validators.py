import re


def validate_email(email):
    if not email:
        return 'Email is required.'
    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(email_regex, email):
        return 'Email must be valid.'
    return None


def validate_registration_data(payload):
    errors = {}
    if not payload.get('username'):
        errors['username'] = 'Username is required.'
    if not payload.get('email'):
        errors['email'] = 'Email is required.'
    elif validate_email(payload['email']):
        errors['email'] = validate_email(payload['email'])
    if not payload.get('password'):
        errors['password'] = 'Password is required.'
    elif len(payload['password']) < 8:
        errors['password'] = 'Password must be at least 8 characters.'
    return errors


def validate_login_data(payload):
    errors = {}
    if not payload.get('email'):
        errors['email'] = 'Email is required.'
    if not payload.get('password'):
        errors['password'] = 'Password is required.'
    return errors
