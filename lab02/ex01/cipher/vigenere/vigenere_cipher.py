class VigenereCipher:
    def __init__(self):
        pass

    def _clean_key(self, key):
        cleaned = [ch.upper() for ch in key if ch.isascii() and ch.isalpha()]
        if not cleaned:
            raise ValueError("Key must contain at least one alphabetic character")
        return cleaned

    def vigenere_encrypt(self, plain_text, key):
        cleaned_key = self._clean_key(key)
        encrypted_text = ""
        key_index = 0
        for char in plain_text:
            if char.isascii() and char.isalpha():
                key_shift = ord(cleaned_key[key_index % len(cleaned_key)]) - ord('A')
                if char.isupper():
                    encrypted_text += chr((ord(char) - ord('A') + key_shift) % 26 + ord('A'))
                else:
                    encrypted_text += chr((ord(char) - ord('a') + key_shift) % 26 + ord('a'))
                key_index += 1
            else:
                encrypted_text += char
        return encrypted_text

    def vigenere_decrypt(self, encrypted_text, key):
        cleaned_key = self._clean_key(key)
        decrypted_text = ""
        key_index = 0
        for char in encrypted_text:
            if char.isascii() and char.isalpha():
                key_shift = ord(cleaned_key[key_index % len(cleaned_key)]) - ord('A')
                if char.isupper():
                    decrypted_text += chr((ord(char) - ord('A') - key_shift) % 26 + ord('A'))
                else:
                    decrypted_text += chr((ord(char) - ord('a') - key_shift) % 26 + ord('a'))
                key_index += 1
            else:
                decrypted_text += char
        return decrypted_text