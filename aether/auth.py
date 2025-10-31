import hmac
import hashlib
import logging
import base64
import json

SECRET_KEY = b'supersecretkey'  # In production, load from config or environment

def sign_message(message: str) -> str:
    """
    Sign a message using HMAC-SHA256.
    Args:
        message (str): The message to sign.
    Returns:
        str: The hexadecimal signature.
    """
    return hmac.new(SECRET_KEY, message.encode(), hashlib.sha256).hexdigest()

def verify_message(message: str, signature: str) -> bool:
    """
    Verify a message signature using HMAC-SHA256.
    Args:
        message (str): The message to verify.
        signature (str): The signature to compare.
    Returns:
        bool: True if valid, False otherwise.
    """
    valid = hmac.compare_digest(sign_message(message), signature)
    logging.info(f"Verifying message: valid={valid}")
    return valid

def generate_token(payload: dict) -> str:
    """
    Generate a signed token (e.g., for API authentication).
    The token is a base64-encoded payload and signature, separated by a dot.
    """
    header = {'alg': 'HS256', 'typ': 'JWT'}
    encoded_header = base64.urlsafe_b64encode(json.dumps(header).encode()).rstrip(b'=').decode()
    encoded_payload = base64.urlsafe_b64encode(json.dumps(payload).encode()).rstrip(b'=').decode()
    
    message = f"{encoded_header}.{encoded_payload}"
    signature = sign_message(message)
    
    return f"{message}.{signature}"

def validate_token(token: str) -> dict | None:
    """
    Validate a signed token and return its payload if valid.
    """
    try:
        parts = token.split('.')
        if len(parts) != 3:
            logging.warning("Invalid token format")
            return None
            
        encoded_header, encoded_payload, signature = parts
        message = f"{encoded_header}.{encoded_payload}"

        if verify_message(message, signature):
            decoded_payload = base64.urlsafe_b64decode(encoded_payload + '==').decode()
            return json.loads(decoded_payload)
        else:
            logging.warning("Invalid token signature")
            return None
    except Exception as e:
        logging.error(f"Token validation failed: {e}")
        return None