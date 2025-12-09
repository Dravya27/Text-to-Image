import requests
from PIL import Image
from io import BytesIO
from config import apikay

api_url = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium"

def generate_image_from_text(prompt: str) -> Image.Image:
    headers = {"Authorization": f"Bearer {apikay}"}
    payload = {"inputs": prompt}  # FIXED typo

    try:
        response = requests.post(api_url, headers=headers, json=payload, timeout=60)
        response.raise_for_status()

        # Try to load image from binary content
        try:
            image = Image.open(BytesIO(response.content))
            return image   # FIXED
        except Exception:
            raise Exception(f"API returned non-image content: {response.text}")

    except requests.exceptions.RequestException as e:
        raise Exception(f"Request failed: {e}")

def main():
    print("Welcome to the Text-to-Image Generator")
    print("Type 'exit' to quit\n")

    while True:
        prompt = input("Enter a description for the image:\n").strip()
        if prompt.lower() == 'exit':
            print("Goodbye!")
            break

        print("\nGenerating image...\n")

        try:
            image = generate_image_from_text(prompt)
            image.show()

            save_option = input("Do you want to save this image? (yes/no): ").strip().lower()
            if save_option == 'yes':
                file_name = input("Enter a name (without extension): ").strip() or "generated_image"
                
                # Clean filename
                file_name = "".join(c for c in file_name if c.isalnum() or c in ('_', '-')).rstrip()

                image.save(f"{file_name}.png")   # FIXED
                print(f"Image saved as {file_name}.png\n")

        except Exception as e:
            print(f"An error occurred: {e}\n")

        print("-" * 80 + "\n")

if __name__ == "__main__":
    main()
