import cv2
import mediapipe as mp
import os

class FaceDetector:
    def __init__(self):
        self.mp_face = mp.solutions.face_detection
        self.detector = self.mp_face.FaceDetection(
            model_selection=1,
            min_detection_confidence=0.5
        )

    def detect_face(self, image_path, output_path):
        image = cv2.imread(image_path)

        if image is None:
            raise Exception("Input image not found")

        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.detector.process(rgb)

        if not results.detections:
            raise Exception("No face detected")

        h, w, _ = image.shape
        detection = results.detections[0]
        bbox = detection.location_data.relative_bounding_box

        x = int(bbox.xmin * w)
        y = int(bbox.ymin * h)
        bw = int(bbox.width * w)
        bh = int(bbox.height * h)

        face = image[y:y+bh, x:x+bw]

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        cv2.imwrite(output_path, face)

        return output_path
