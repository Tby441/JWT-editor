import jwt

test_token = jwt.encode({"user" : "tby441"}, "secret", algorithm="HS256")
print(test_token)