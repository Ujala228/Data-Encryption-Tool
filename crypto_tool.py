import json
import os
import base64

def custom_encrypt(plain_text, key):
    """
    Encrypts text using character shifting, a secret key, and base64 encoding.
    """
    encrypted_chars = []
    key_length = len(key)
    
    for i, char in enumerate(plain_text):
        # Key ka use karte hue shift value nikalna
        key_char = key[i % key_length]
        shift = ord(key_char) % 10  # 0-9 ke darmiyan shift
        
        # Character ko shift karna aur XOR logic apply karna
        shifted_char = chr((ord(char) + shift) ^ 5)
        encrypted_chars.append(shifted_char)
        
    # Final output ko non-readable banane ke liye base64 me convert karna
    combined_string = "".join(encrypted_chars)
    bytes_data = combined_string.encode('utf-8')
    base64_bytes = base64.b64encode(bytes_data)
    
    return base64_bytes.decode('utf-8')


def custom_decrypt(encrypted_text, key):
    """
    Reverses the custom encryption logic to get the original text back.
    """
    try:
        # Base64 decode karna
        base64_bytes = encrypted_text.encode('utf-8')
        decoded_bytes = base64.b64decode(base64_bytes)
        combined_string = decoded_bytes.decode('utf-8')
        
        decrypted_chars = []
        key_length = len(key)
        
        for i, char in enumerate(combined_string):
            key_char = key[i % key_length]
            shift = ord(key_char) % 10
            
            # Reverse XOR and reverse shift
            un_xor_char = chr(ord(char) ^ 5)
            original_char = chr(ord(un_xor_char) - shift)
            decrypted_chars.append(original_char)
            
        return "".join(decrypted_chars)
    except Exception:
        return None


def save_data_to_file(filename, data):
    """Saves the encrypted data dictionary into a JSON file."""
    try:
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)
        return True
    except IOError:
        return False


def load_data_from_file(filename):
    """Loads encrypted data from a JSON file."""
    if not os.path.exists(filename):
        print(f"\n[Error] File '{filename}' nahi mili!")
        return None
        
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        print("\n[Error] File read karne me masla hua ya data corrupt hai.")
        return None


def main():
    # Run time par temporary data store karne ke liye
    current_encrypted_data = None 
    
    while True:
        print("\n" + "="*35)
        print("   DATA ENCRYPTION & DECRYPTION TOOL   ")
        print("="*35)
        print("1. Encrypt Data")
        print("2. Decrypt Data")
        print("3. Save Encrypted Data to File")
        print("4. Load & Decrypt From File")
        print("5. Exit")
        print("="*35)
        
        choice = input("Option select karein (1-5): ").strip()
        
        if choice == '1':
            text = input("\nEncrypt karne ke liye text likhein: ")
            if not text:
                print("Text khali nahi hona chahiye!")
                continue
                
            key = input("Secret Key/Password enter karein: ")
            if not key:
                print("Key lazmi hai!")
                continue
                
            current_encrypted_data = custom_encrypt(text, key)
            print(f"\n[Success] Data Encrypt ho gaya!")
            print(f"Encrypted Output: {current_encrypted_data}")
            
        elif choice == '2':
            if not current_encrypted_data:
                text_to_decrypt = input("\nEncrypted text paste karein: ").strip()
            else:
                print(f"\nDefault encrypted text mila: {current_encrypted_data}")
                use_current = input("Kya isi ko decrypt karna hai? (y/n): ").lower()
                if use_current == 'y':
                    text_to_decrypt = current_encrypted_data
                else:
                    text_to_decrypt = input("Encrypted text paste karein: ").strip()
            
            if not text_to_decrypt:
                print("Data missing!")
                continue
                
            key = input("Secret Key/Password enter karein: ")
            
            decrypted_result = custom_decrypt(text_to_decrypt, key)
            if decrypted_result:
                print(f"\n[Success] Decrypted Text: {decrypted_result}")
            else:
                print("\n[Error] Decryption fail ho gayi! Shayad password galat hai.")
                
        elif choice == '3':
            if not current_encrypted_data:
                print("\n[Alert] Pehle option 1 use kar ke data encrypt karein, phir save hoga.")
                continue
                
            filename = input("\nFile ka naam rakhein (e.g., secret.json): ").strip()
            if not filename.endswith('.json'):
                filename += '.json'
                
            file_structure = {"encrypted_content": current_encrypted_data}
            
            if save_data_to_file(filename, file_structure):
                print(f"\n[Success] Data successfully '{filename}' me save ho gaya hai.")
            else:
                print("\n[Error] File save karne me koi masla hua.")
                
        elif choice == '4':
            filename = input("\nFile ka naam enter karein jise load karna hai: ").strip()
            if not filename.endswith('.json'):
                filename += '.json'
                
            loaded_data = load_data_from_file(filename)
            if loaded_data and "encrypted_content" in loaded_data:
                enc_text = loaded_data["encrypted_content"]
                print(f"\nEncrypted data load ho gaya: {enc_text}")
                
                key = input("Ise kholne ke liye Secret Key/Password lagayein: ")
                decrypted_result = custom_decrypt(enc_text, key)
                
                if decrypted_result:
                    print(f"\n[Success] Decrypted Data: {decrypted_result}")
                else:
                    print("\n[Error] Galat Password! Data decrypt nahi ho saka.")
                    
        elif choice == '5':
            print("\nProgram khatam ho raha hai. Goodbye!")
            break
        else:
            print("\nGalat option! Please 1 se 5 ke darmiyan select karein.")


if __name__ == "__main__":
    main()
