class PlayFairCipher:
    def __init__(self):
        pass

    def create_playfair_matrix(self, key):
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        key = key.upper().replace("J", "I")
        matrix = []
        seen = set()

        for letter in key:
            if letter in alphabet and letter not in seen:
                matrix.append(letter)
                seen.add(letter)

        for letter in alphabet:
            if letter not in seen:
                matrix.append(letter)
                seen.add(letter)

        playfair_matrix = [matrix[i:i+5] for i in range(0, 25, 5)]
        return playfair_matrix

    def find_letter_coords(self, matrix, letter):
        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == letter:
                    return row, col
        raise ValueError(f"Character {letter!r} not found in Playfair matrix")

    def playfair_encrypt(self, plain_text, matrix):
        cleaned = [ch for ch in plain_text.upper().replace("J", "I") if "A" <= ch <= "Z"]
        pairs = []
        i = 0
        while i < len(cleaned):
            first = cleaned[i]
            if i + 1 < len(cleaned):
                second = cleaned[i + 1]
                if first == second:
                    filler = "X" if first != "X" else "Q"
                    pairs.append((first, filler))
                    i += 1
                else:
                    pairs.append((first, second))
                    i += 2
            else:
                filler = "X" if first != "X" else "Q"
                pairs.append((first, filler))
                i += 1

        encrypted_text = ""
        for first, second in pairs:
            row1, col1 = self.find_letter_coords(matrix, first)
            row2, col2 = self.find_letter_coords(matrix, second)
            if row1 == row2:
                encrypted_text += matrix[row1][(col1 + 1) % 5] + matrix[row2][(col2 + 1) % 5]
            elif col1 == col2:
                encrypted_text += matrix[(row1 + 1) % 5][col1] + matrix[(row2 + 1) % 5][col2]
            else:
                encrypted_text += matrix[row1][col2] + matrix[row2][col1]
        return encrypted_text

    def playfair_decrypt(self, cipher_text, matrix):
        cleaned = "".join(ch for ch in cipher_text.upper().replace("J", "I") if "A" <= ch <= "Z")
        if not cleaned:
            return ""
        if len(cleaned) % 2 != 0:
            raise ValueError("Cipher text must have an even number of letters")

        decrypted_text = ""
        for i in range(0, len(cleaned), 2):
            row1, col1 = self.find_letter_coords(matrix, cleaned[i])
            row2, col2 = self.find_letter_coords(matrix, cleaned[i + 1])

            if row1 == row2:
                decrypted_text += matrix[row1][(col1 - 1) % 5] + matrix[row2][(col2 - 1) % 5]
            elif col1 == col2:
                decrypted_text += matrix[(row1 - 1) % 5][col1] + matrix[(row2 - 1) % 5][col2]
            else:
                decrypted_text += matrix[row1][col2] + matrix[row2][col1]

        result = []
        for i, ch in enumerate(decrypted_text):
            if (
                i % 2 == 1
                and 0 < i < len(decrypted_text) - 1
                and ch == "X"
                and decrypted_text[i - 1] == decrypted_text[i + 1]
            ):
                continue
            result.append(ch)

        if result and result[-1] == "X":
            result.pop()

        return "".join(result)