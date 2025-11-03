from PIL import Image
import numpy as np

def encrypt_image(image_path, key, method):
    image = Image.open(image_path)
    pixels = np.array(image)
    if method == "swap":
        np.random.seed(key)
        np.random.shuffle(pixels)
    elif method == "math":
        pixels = (pixels + key) % 256
    else:
        raise ValueError("Invalid method! Choose 'swap' or 'math'.")
    encrypted_image = Image.fromarray(pixels.astype(np.uint8))
    encrypted_image.save("encrypted_image.png")
    print("✅ Image encrypted and saved as 'encrypted_image.png'.")
def decrypt_image(image_path, key, method):
    image = Image.open(image_path)
    pixels = np.array(image)
    if method == "swap":
        np.random.seed(key)
        indices = np.arange(len(pixels))
        np.random.shuffle(indices)
        reverse_indices = np.argsort(indices)
        pixels = pixels[reverse_indices]
    elif method == "math":
        pixels = (pixels - key) % 256
    else:
        raise ValueError("Invalid method! Choose 'swap' or 'math'.")
    decrypted_image = Image.fromarray(pixels.astype(np.uint8))
    decrypted_image.save("decrypted_image.png")
    print("✅ Image decrypted and saved as 'decrypted_image.png'.")
print("=== Simple Image Encryption Tool ===")
choice = input("Enter 1 to Encrypt or 2 to Decrypt: ")
image_path = input("Enter image file path: ")
key = int(input("Enter numeric key (e.g., 23): "))
method = input("Choose method ('swap' or 'math'): ").lower()
if choice == "1":
    encrypt_image(image_path, key, method)
elif choice == "2":
    decrypt_image(image_path, key, method)
else:
    print("❌ Invalid choice! Please enter 1 or 2.")