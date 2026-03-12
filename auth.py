import jwt
from datetime import datetime, timedelta, timezone
from flask import request, jsonify
from functools import wraps
import os

JWT_SECRET = os.getenv("JWT_SECRET")

def gerar_token(usuario_id):
    payload = {
        "user_id": usuario_id,
        "exp": datetime.now(timezone.utc) + timedelta(hours=2)
    }
    return jwt.encode(payload, JWT_SECRET, algorithm="HS256")

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify({"message":"O token é obrigatorio."}), 401
        
        try:
            token = auth_header.split(" ")[1]

            data = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])

            current_user = data["user_id"]

        except:
            return jsonify({"message":"Token invalido."})
        
        return f(current_user, *args, **kwargs)
    
    return decorated
        