from deepface import DeepFace
from typing import Tuple


class FaceVerifierDeep:
    def __init__(self, model_name: str = "Facenet", distance_threshold: float = 0.6):
        self.model_name = model_name
        self.distance_threshold = distance_threshold

    def compare_faces(self, selfie_path: str, document_path: str) -> Tuple[float, bool]:
        """
        Use DeepFace to compare two images and return similarity score and match status.
        """
        try:
            result = DeepFace.verify(
                img1_path=selfie_path,
                img2_path=document_path,
                model_name=self.model_name,
                enforce_detection=True
            )
            distance = round(result["distance"], 4)
            is_match = distance < 0.5
            print(distance, is_match)
            return distance, is_match

        except Exception as e:
            print(f"[DeepFace Error] {e}")
            return -1.0, False

verifier = FaceVerifierDeep()
score, match = verifier.compare_faces("data/uploads/selfie.jpg", "data/uploads/sample_id.jpg")
print(f"Score: {score}, Match: {match}")