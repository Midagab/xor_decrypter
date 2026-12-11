#!/usr/bin/env python3
"""
Single-Byte XOR Decryption Tool
ASTU Excellence Club | Cybersecurity Bootcamp
"""


def parse_key(key_input: str) -> int:
    """
    Parse a user-supplied single-byte hexadecimal XOR key into an integer (0-255).
    Accepts both '0x'-prefixed hex (e.g., '0x42', '0x2a') and unprefixed hex
    (e.g., '42', '2a').
    """
    cleaned = key_input.strip().lower()
    if cleaned.startswith("0x"):
        cleaned = cleaned[2:]

    if not cleaned:
        raise ValueError("XOR key cannot be empty.")

    # Parse in base 16 so '42' and '0x42' both evaluate to 0x42 (66)
    key = int(cleaned, 16)
    if not (0 <= key <= 255):
        raise ValueError("Single-byte XOR key must be between 00 and FF (0x00 - 0xFF).")
    return key


def xor_decrypt(hex_ciphertext: str, key: int) -> str:
    """
    Convert a hexadecimal ciphertext string into raw bytes, XOR each byte
    with the integer key, and decode the resulting bytes as text.
    """
    cleaned_hex = "".join(hex_ciphertext.split())
    if not cleaned_hex:
        raise ValueError("Ciphertext cannot be empty.")

    cipher_bytes = bytes.fromhex(cleaned_hex)
    decrypted_bytes = bytes(byte ^ key for byte in cipher_bytes)
    return decrypted_bytes.decode("utf-8", errors="replace")


def main():
    try:
        # 1. Prompt the user for the hex XOR key (with or without '0x') and hex ciphertext
        raw_key = input("Enter XOR key (e.g., 42 or 0x42): ")
        key = parse_key(raw_key)

        raw_hex = input("Enter ciphertext (HEX): ")

        # 2. Perform XOR decryption
        plaintext = xor_decrypt(raw_hex, key)

        # 3. Display the decrypted plaintext
        print(f"\nDecrypted message: {plaintext}")

    except ValueError as err:
        print(f"\n[Error] Invalid input: {err}")


if __name__ == "__main__":
    main()