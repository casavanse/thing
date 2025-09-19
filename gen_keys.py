from Crypto.PublicKey import RSA

key = RSA.generate(2018)
private_key = key.export_key()
public_key = key.publickey().export_key()

with open("private.pem", "wb") as file:
    file.write(private_key)

with open("public.pem", "wb") as file:
    file.write(public_key)

print("Keys generated: private.pem (server), public.pem (clients)")