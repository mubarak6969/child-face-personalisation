from face_detect import FaceDetector

detector = FaceDetector()

# input_image = "../uploads/piclumen-1744033346326.png"
input_image = "../uploads/vijay.png"
output_face = "input/face.png"

result = detector.detect_and_crop(input_image, output_face)
print("Face cropped and saved at:", result)
