import os
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305


def generate_key(filename = "secret.key"):
    #create a new random key
    key = ChaCha20Poly1305.generate_key()
    #save the key to a file
    with open(filename, "wb") as file:
        file.write(key)
    print(f"Key generated {filename}")
    return key

def load_key(filename = "secret.key"):
    #read the key from a file
    with open(filename, "rb") as file:
        key = file.read()
    return key

def encrypt(input_file, output_file, key, additional_data = None):
    #read the file we want to encrypt
    with open(input_file, "rb") as file:
        plaintext = file.read()

    #create a random nonce
    nonce = os.urandom(12)

    #prepare additional data if provided
    if additional_data:
        aad = additional_data.encode("utf-8")
    else:
        aad = b""

    #create cipher and encrypt the data
    cipher = ChaCha20Poly1305(key)
    ciphertext = cipher.encrypt(nonce, plaintext, aad)

    #write encrypted data to output file
    with open(output_file, "wb") as file:
        #write the length of additional data
        file.write(len(aad).to_bytes(4, "little"))
        #write the length of ciphertext
        file.write(len(ciphertext).to_bytes(4, "little"))

        #write the nonce
        file.write(nonce)

        #write additional data if exists
        if aad:
            file.write(aad)

        #write the encrypted data
        file.write(ciphertext)

        #show information
        print(f"Nonce: {nonce}")
        print(f"Plaintext length: {len(plaintext)}")
        print(f"Ciphertext length: {len(ciphertext)}")

        if additional_data:
            print(f"Additional data: {additional_data}")


def decrypt(input_file, output_file, key):
    try:
        #read the encrypted file
        with open(input_file, "rb") as file:
            #read the length of additional data (convert 4 bytes to integer)
            aad_length = int.from_bytes(file.read(4), "little")
            #read the length of ciphertext (convert 4 bytes to integer)
            ciphertext_length = int.from_bytes(file.read(4), "little")

            #read the nonce
            nonce = file.read(12)

            #read additional data if exists
            if aad_length > 0:
                aad = file.read(aad_length)
            else:
                aad = b""

            #read the encrypted data
            ciphertext = file.read(ciphertext_length)

            #decrypt the data
            cipher = ChaCha20Poly1305(key)
            plaintext = cipher.decrypt(nonce, ciphertext, aad)

        #write decrypted data to output file
        with open(output_file, "wb") as file:
            file.write(plaintext)

    except InvalidTag:
        print("ERROR: Key is incorrect, nonce is incorrect or encrypted file has been modified!")

    except Exception as e:
        print(f"An error occurred {e}")



#USAGE EXAMPLE

#generate key
print("Generating key...")
key = generate_key("secret.key")

#create a test file
test_content = "This is an example file. Replace with your own data."
with open("whatsapp.txt", "w", encoding="utf-8") as file:
    file.write(test_content)

#encrypt the file
print("Encrypting...")
encrypt("whatsapp.txt", "encrypted.txt", key, additional_data = "whatsapp.txt")

#decrypt the file
print("Decrypting...")
decrypt("encrypted.txt", "decrypted.txt", key)

#check if decryption worked correctly
with open("decrypted.txt", "r",encoding="utf-8") as file:
    decrypted_content = file.read()

    if decrypted_content == test_content:
        print("Contents matched.")
    else:
        print("Contents did not match!")


