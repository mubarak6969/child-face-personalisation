import requests
import time
import os

REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN")

class InstantIDGenerator:
    def generate(self, face_image_path, base_image_path, output_path):
        headers = {
            "Authorization": f"Token {REPLICATE_API_TOKEN}",
            "Content-Type": "application/json",
        }

        # Step 1: create prediction
        response = requests.post(
            "https://api.replicate.com/v1/predictions",
            headers=headers,
            json={
                "version": "4a8e2f5b7a5c6e8d9c7e4f9b1a6f7d8e9c5a1b2c3d4e5f6a7b8c9d0e",
                "input": {
                    "image": open(base_image_path, "rb").read(),
                    "face_image": open(face_image_path, "rb").read(),
                    "prompt": "children story book illustration, soft colors, cute style",
                },
            },
        )

        response.raise_for_status()
        prediction = response.json()
        prediction_id = prediction["id"]

        # Step 2: poll until finished
        while True:
            poll = requests.get(
                f"https://api.replicate.com/v1/predictions/{prediction_id}",
                headers=headers,
            )
            poll.raise_for_status()
            data = poll.json()

            if data["status"] == "succeeded":
                image_url = data["output"][0]
                image_data = requests.get(image_url).content
                with open(output_path, "wb") as f:
                    f.write(image_data)
                return output_path

            if data["status"] == "failed":
                raise Exception("Instant-ID generation failed")

            time.sleep(2)
