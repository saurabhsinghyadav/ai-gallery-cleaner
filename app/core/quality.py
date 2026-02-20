"""Image quality assessment utilities."""

import cv2
import numpy as np

from app.config.settings import (
    FACE_DETECTION_MIN_NEIGHBORS,
    FACE_DETECTION_SCALE_FACTOR,
    FACE_SCORE_MULTIPLIER,
    QUALITY_WEIGHTS,
)


class QualityScorer:
    """Image quality assessment using multiple metrics."""

    def __init__(self):
        """Initialize face detection cascade classifier."""
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

    def calculate_sharpness(self, image_path: str) -> float:
        """
        Calculate image sharpness using Laplacian variance.

        Args:
            image_path: Path to the image file

        Returns:
            Sharpness score (higher is sharper)
        """
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            return 0.0
        return float(cv2.Laplacian(img, cv2.CV_64F).var())

    def calculate_brightness(self, image_path: str) -> float:
        """
        Calculate image brightness using mean pixel intensity.

        Args:
            image_path: Path to the image file

        Returns:
            Brightness score (0-255 range)
        """
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            return 0.0
        return float(np.mean(img))

    def calculate_face_score(self, image_path: str) -> float:
        """
        Calculate face detection score (bonus for photos with faces).

        Args:
            image_path: Path to the image file

        Returns:
            Face score (number of faces * multiplier)
        """
        img = cv2.imread(image_path)
        if img is None:
            return 0.0

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray, FACE_DETECTION_SCALE_FACTOR, FACE_DETECTION_MIN_NEIGHBORS
        )
        return float(len(faces) * FACE_SCORE_MULTIPLIER)

    def calculate_quality_score(self, image_path: str) -> float:
        """
        Calculate overall quality score combining multiple metrics.

        Args:
            image_path: Path to the image file

        Returns:
            Combined quality score
        """
        sharpness = self.calculate_sharpness(image_path)
        brightness = self.calculate_brightness(image_path)
        face_score = self.calculate_face_score(image_path)

        return (
            sharpness * QUALITY_WEIGHTS["sharpness"]
            + brightness * QUALITY_WEIGHTS["brightness"]
            + face_score * QUALITY_WEIGHTS["face_score"]
        )


# Global singleton instance
_quality_scorer = None


def get_quality_scorer() -> QualityScorer:
    """Get or create the global quality scorer instance."""
    global _quality_scorer
    if _quality_scorer is None:
        _quality_scorer = QualityScorer()
    return _quality_scorer
