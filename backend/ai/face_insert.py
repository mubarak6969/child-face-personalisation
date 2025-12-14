import cv2
import numpy as np
import os

class FaceInserter:
    def insert_face(self, face_path, base_path, output_path):
        base = cv2.imread(base_path)
        face = cv2.imread(face_path)

        if base is None or face is None:
            raise Exception("Image not found")

        base_h, base_w, _ = base.shape

        face_size = 160
        face = cv2.resize(face, (face_size, face_size))

        mask = np.zeros((face_size, face_size), dtype=np.uint8)
        cv2.circle(mask, (face_size//2, face_size//2), face_size//2 - 5, 255, -1)

        mask_3 = cv2.merge([mask, mask, mask])
        face_masked = cv2.bitwise_and(face, mask_3)

        x_offset = base_w // 2 - face_size // 2
        y_offset = base_h // 2 - face_size // 2 - 20

        roi = base[y_offset:y_offset+face_size, x_offset:x_offset+face_size]
        roi_bg = cv2.bitwise_and(roi, cv2.bitwise_not(mask_3))

        combined = cv2.add(roi_bg, face_masked)
        base[y_offset:y_offset+face_size, x_offset:x_offset+face_size] = combined

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        cv2.imwrite(output_path, base)

        return output_path
