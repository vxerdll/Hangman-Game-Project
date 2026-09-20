import random
import string

chars= " " + string.punctuation + string.ascii_letters + string.digits
chars= list(chars)

keys=chars.copy()

random.shuffle(keys)

plain_text=input("enter a messege to encrypte: ")
cipher_text=""

for letter in plain_text:
  index=chars.index(letter)
  cipher_text+=keys[index]
print(f"original messege: {plain_text}")
print(f"encripted messege: {cipher_text}")


cipher_text=input("enter a messege to encrypte: ")
plain_text=""

for letter in cipher_text:
  index=keys.index(letter)
  plain_text+=chars[index]
print(f"encripted messege: {cipher_text}")
print(f"original messege: {plain_text}")
