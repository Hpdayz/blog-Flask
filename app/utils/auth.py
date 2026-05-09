import jwt
import datetime
from functools import wraps
from flask import request, current_app, g
from app.utils.response import fail


def generate_token(user_id, username):
    payload = {
        'user_id': user_id,
        'username': username,
        'exp': datetime.datetime.now(datetime.timezone.utc) +
               datetime.timedelta(hours=current_app.config['JWT_EXPIRATION_HOURS']),
        'iat': datetime.datetime.now(datetime.timezone.utc)
    }
    return jwt.encode(payload, current_app.config['SECRET_KEY'], algorithm='HS256')


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization', '')
        if not auth_header:
            # 401 triggers frontend redirect to /login
            return fail('未登录或登录已过期', code=401), 401

        try:
            payload = jwt.decode(
                auth_header,
                current_app.config['SECRET_KEY'],
                algorithms=['HS256']
            )
            g.user_id = payload['user_id']
            g.username = payload['username']
        except jwt.ExpiredSignatureError:
            return fail('登录已过期', code=401), 401
        except jwt.InvalidTokenError:
            return fail('无效的令牌', code=401), 401

        return f(*args, **kwargs)

    return decorated
