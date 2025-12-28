class CipherDescriptor:
    def __init__(self, cipher_type="caesar", shift=3):
        self.cipher_type = cipher_type
        self.shift = shift

    def __get__(self, instance, owner):
        return self

    def encrypt(self, text):
        result = ""

        if self.cipher_type == "caesar":
            for char in text:
                if 'a' <= char <= 'z':
                    result += chr((ord(char) - ord('a') + self.shift) % 26 + ord('a'))
                elif 'A' <= char <= 'Z':
                    result += chr((ord(char) - ord('A') + self.shift) % 26 + ord('A'))
                else:
                    result += char

        elif self.cipher_type == "atbash":
            for char in text:
                if 'a' <= char <= 'z':
                    result += chr(ord('z') - (ord(char) - ord('a')))
                elif 'A' <= char <= 'Z':
                    result += chr(ord('Z') - (ord(char) - ord('A')))
                else:
                    result += char

        return result

    def decrypt(self, text):
        if self.cipher_type == "caesar":
            result = ""
            for char in text:
                if 'a' <= char <= 'z':
                    result += chr((ord(char) - ord('a') - self.shift) % 26 + ord('a'))
                elif 'A' <= char <= 'Z':
                    result += chr((ord(char) - ord('A') - self.shift) % 26 + ord('A'))
                else:
                    result += char
            return result

        elif self.cipher_type == "atbash":
            return self.encrypt(text)


class MyClass:
    caesar = CipherDescriptor("caesar", 3)
    atbash = CipherDescriptor("atbash")


obj = MyClass()

text = "Skoro sessia :("
print(f"\nТекст: {text}")
print(f"Цезарь: {obj.caesar.encrypt(text)}")
print(f"Атбаш: {obj.atbash.encrypt(text)}")
