import base64
import os
import json
from typing import Dict, Optional
from groq import Groq


class GroqVisionExtractor:
    def __init__(self, api_key: Optional[str] = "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"):
        """
        Initialize Groq Vision Extractor using the given API key.
        """
        self.api_key = api_key or os.environ.get("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ API key is missing.")
        self.client = Groq(api_key=self.api_key)
        self.model = "meta-llama/llama-4-scout-17b-16e-instruct"

    def encode_image_to_base64(self, image_path: str) -> str:
        """
        Convert an image to base64 encoded string.
        """
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode("utf-8")

    def extract_fields(self, image_path: str, prompt: Optional[str] = None) -> Dict:
        """
        Extract structured fields from a document image using Groq Vision.
        Returns parsed JSON if possible, or raw output if parsing fails.
        """
        base64_image = self.encode_image_to_base64(image_path)

        prompt = prompt or (
                "You are a KYC document assistant for a bank. From the given document image, extract the following fields and return only a valid JSON object. "
                "Strictly avoid any explanation or extra commentary. The expected fields are:\n"
                "- full_name\n"
                "- date_of_birth\n"
                "- pan_number\n"
                "- aadhaar_number\n"
                "- address\n"
                "- email\n"
                "- mobile\n"
                "- document_type\n"
                "- account_type (if mentioned, else 'Unknown')\n"
                "- kyc_status (return 'Verified', 'Unverified', or 'Missing')\n\n"
                "Output strictly in this JSON format:\n"
                "{\n"
                '  "full_name": "John Doe",\n'
                '  "date_of_birth": "1992-05-20",\n'
                '  "pan_number": "ABCDE1234F",\n'
                '  "aadhaar_number": "1234-5678-9012",\n'
                '  "address": "123 Elm Street, Springfield, IL",\n'
                '  "email": "john.doe@email.com",\n'
                '  "mobile": "+91-9876543210",\n'
                '  "document_type": "Aadhaar Card",\n'
                '  "account_type": "Savings",\n'
                '  "kyc_status": "Verified"\n'
                "}\n\n"
                "Return only valid JSON with all the fields, even if values are empty or marked as 'Missing'. Do not include markdown or extra text."
            )

        # prompt = prompt or (
        #     "You are a KYC document assistant. From each document image, extract the following fields:\n"
        #     "- full_name\n- date_of_birth\n- address\n- document_number\n- document_type\n\n"
        #     "Return your answer in this **exact JSON format**, and do not include any explanation or extra text:\n"
        #     "{\n"
        #     '  "full_name": "John Doe",\n'
        #     '  "date_of_birth": "1992-05-20",\n'
        #     '  "address": "123 Elm Street, Springfield, IL",\n'
        #     '  "document_number": "AB1234567",\n'
        #     '  "document_type": "Aadhaar Card"\n'
        #     "}\n\n"
        #     "Strictly return only the JSON output. Do not include any markdown, notes, or additional commentary."
        # )

        chat_completion = self.client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}},
                    ],
                }
            ],
            model=self.model,
            temperature=0.2,
            max_tokens=1000,
        )

        content = chat_completion.choices[0].message.content.strip()

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return {"raw_response": content}

def process_multiple_images(image_folder: str):
    extractor = GroqVisionExtractor()
    results = {}

    for filename in os.listdir(image_folder):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            image_path = os.path.join(image_folder, filename)
            print(f"Processing: {filename}")
            try:
                result = extractor.extract_fields(image_path)
                print(result)
                results[filename] = result
            except Exception as e:
                print(f"Error processing {filename}: {e}")
                results[filename] = {"error": str(e)}

    return results

if __name__ == "__main__":
    image_folder = r"C:\Users\Pranav Vale\Desktop\KYC_Integration\data\uploads"  # Your folder with multiple images
    output_file = r"C:/Users/Pranav Vale/Desktop/KYC_Integration/outputs/extracted_fields.json"

    extracted_data = process_multiple_images(image_folder)

    os.makedirs("outputs", exist_ok=True)
    with open(output_file, "w") as f:
        json.dump(extracted_data, f, indent=2)

    print(f"\n✅ Extraction complete. Results saved to {output_file}")