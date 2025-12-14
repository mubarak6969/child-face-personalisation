from face_insert import FaceInserter

inserter = FaceInserter()

result = inserter.insert_face(
    "input/face.png",
    "reference/base_illustration.png",
    "output/personalised.png"
)

print("Personalised image saved at:", result)
