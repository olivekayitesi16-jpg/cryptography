#cryptograhy
import tkinter as tk
from tkinter import messagebox
from Crypto.Cipher import AES
from Crypto.Cipher import get_random_bytes
from Crypto.Protocol.KDF import PBKDF2
import base64

#===========================================================
# 1. CRYPTOGRAPHY BACKED FUNCTION
#===========================================================

def generate_key(password,salt):
    """"
    PBKDF2(Password-based key deviation function 2)
    this turns a weak user password into a strong 256-bit cryptographyic"""
    # we use a'salt'so that two people with the same password get dif
    # dklen=32 result in 32-byte(256-bit)key,required for AES- 256
    return PDKDF2(password,salt,dklen=32)
def encrypt_message(password_message)
    """"
    core encryption logic:
    take string message and return a dictionary of encryption components
    """
    #1. generate a andom 'salt' (unique to this  specific encryption)
    salt=get_random_bytes(16) #16 bytes= 128 bits
    #derives the actual mathematical key the user's password
    key=generate_key(key,AES.mod_eax)
    #3. initialize aes cipher in eax mode(provide privacy and authentication)
    #4. convert text to bytes(.encode),encrypt,it and generae an authentication tag
    ciphertext.tag=cipher.encrypt_and_digest(message.encode())
    return{
        "salt":base64.b64encode(salt).decode(),
        "none":base64.b64encode(ciphertext).decode(),
        "ciphertext":base64.b64encode(ciphertext).decode(),
        "tag":base64.b64encode(tag).decode(),
    }
def decrpyt_message(password,encrypted_deat):
    """
    core decryption logic:
    reverse the process. If the password or data is wrong,it will fail
    """
    #1.
    salt=base64.b64decode(encrypted_data["salt"])
    nonce=base64.b64decode(encrypt_data["nonce"])
    ciphertext=base64.b64decode(encrypt_data["ciphertext"])
    tag=base64.b64decode(encrypt_data["tag"])
    #2.
    key=generate_key(password,salt)
    #3.
    cipher=AES.new(key,AES.MODE_EAX,nonce=nonce)
    #4.
    decrypted=cipher.decrypt_and_verify(ciphertext,tag)
    #5
    return decrypted.decode()
def geneate_key(password,salt):
       return decrpyted.decode()
    #restore
    last_encrypted=None
def encrypt():
     """triggered when the user clicks'Encrypt'"""
     global last_encrypted
     #retrive
     password=password_entry.get()
     message=message_entry.get("1.0,tk.END").strip()
     #basic
     if not password or not message:
          message.showwarning("input error","please enter both password")
          return
     last_encrypted=encrypt_message(password,message)
     #update
     encrypt_text.delete("1.0",tk.END)
     encrypt_text.insert(tk.)END,str(str(last_encrypted))
     decrpyt_text.delete("1.0",tk.END)
def decrypt():
     """Triggered when the user clicks ''Decrypt"""
     if last_encrypted is None:
          messagebox.showwarning("No data",please encrypt a message first)
          return
     password=password_entry.get()
     if not password:
          messagebox.showwarning("input error,please enter password.")
          return