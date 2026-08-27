from app.core.security import create_access_token


token = create_access_token(
    user_id=1,
    role="DOCTOR"
)

print("JWT Token:")
print(token)