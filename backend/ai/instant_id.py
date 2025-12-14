import requests
import time
import os

REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN")
BASE_URL = "https://api.replicate.com/v1"

HEADERS = {
    "Authorization": f"Token {REPLICATE_API_TOKEN}"
}

class InstantIDGenerator:
    def upload_file(self, file_path):
        with open(file_path, "rb") as f:
            response = requests.post(
                f"{BASE_URL}/files",
                headers=HEADERS,
                files={"file": f}
            )
        response.raise_for_status()
        return response.json()["urls"]["get"]

    def generate(self, face_image_path, base_image_path, output_path):
        print("Uploading base illustration...")
        base_url = self.upload_file(base_image_path)

        print("Uploading face image...")
        face_url = self.upload_file(face_image_path)

        print("Starting Instant-ID generation...")
        response = requests.post(
            f"{BASE_URL}/predictions",
            headers={**HEADERS, "Content-Type": "application/json"},
            json={
                "version": "4a8e2f5b7a5c6e8d9c7e4f9b1a6f7d8e9c5a1b2c3d4e5f6a7b8c9d0e",
                "input": {
                    "image": base_url,
                    "face_image": face_url,
                    "prompt": "children story book illustration, soft colors, cute style"
                }
            }
        )

        response.raise_for_status()
        prediction = response.json()
        prediction_id = prediction["id"]

        print("Waiting for result...")
        while True:
            poll = requests.get(
                f"{BASE_URL}/predictions/{prediction_id}",
                headers=HEADERS
            )
            poll.raise_for_status()
            data = poll.json()

            if data["status"] == "succeeded":
                print("Generation succeeded. Downloading image...")
                image_url = data["output"][0]
                image_data = requests.get(image_url).content

                with open(output_path, "wb") as f:
                    f.write(image_data)

                print("Saved at:", output_path)
                return output_path

            if data["status"] == "failed":
                raise Exception("Instant-ID generation failed")

            time.sleep(2)
