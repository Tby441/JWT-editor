import base64
import json
import argparse
import prompt_toolkit
import ast
import jwt

parser = argparse.ArgumentParser()
parser.add_argument("-t", "--token", required=True)
args = parser.parse_args()


print("[>] Decoding...")

header, payload, signature = args.token.split(".")

def decode(part):
    part += '=' * (-len(part) % 4)
    return json.loads(base64.urlsafe_b64decode(part))


decoded_header = decode(header)
decoded_payload = decode(payload)

print(f"[>] Header: {decoded_header}")
print(f"[>] Payload: {decoded_payload}")

modify = input("[?] Would you like to modify the JWT? [Y/N] :")

if modify.lower() == "y":
    edited_header = ""
    edited_payload = ""
    while True:
        default_payload = str(decoded_payload)
        default_header = str(decoded_header)
        edited_payload = prompt_toolkit.prompt("[>] Edit the payload under here:\n", default=default_payload)
        edited_header = prompt_toolkit.prompt("[>] Edit the header under here:\n", default=default_header)
        encode_choice = input("[>] Would you like to encode the new edit? [Y/N]: ")
        if encode_choice.lower() == "y":
            break

    secret = input("[>] Enter secret to sign JWT: ")
    new_payload = ast.literal_eval(edited_payload)
    new_header = ast.literal_eval(edited_header)

    new_token = jwt.encode(
        new_payload,
        secret,
        algorithm=new_header.get("alg", "HS256"),
        headers=new_header
    )

    print("[+] New JWT:")
    print(f"    └── {new_token}")


    



        
