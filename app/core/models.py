"""ML models and embedding extraction utilities."""

import numpy as np
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input
from tensorflow.keras.preprocessing import image as keras_image

from app.config.settings import IMAGE_TARGET_SIZE


class EmbeddingModel:
    """Wrapper for MobileNetV2 embedding extraction."""

    def __init__(self):
        """Initialize the pre-trained MobileNetV2 model."""
        self.model = MobileNetV2(
            weights="imagenet",
            include_top=False,
            pooling="avg",
            input_shape=(*IMAGE_TARGET_SIZE, 3),
        )
        self.cache = {}

    def get_embedding(self, image_path: str) -> np.ndarray | None:
        """
        Extract embedding vector from an image.

        Args:
            image_path: Path to the image file

        Returns:
            Flattened embedding vector or None if extraction fails
        """
        if image_path in self.cache:
            return self.cache[image_path]

        try:
            img = keras_image.load_img(image_path, target_size=IMAGE_TARGET_SIZE)
            x = keras_image.img_to_array(img)
            x = np.expand_dims(x, axis=0)
            x = preprocess_input(x)
            embedding = self.model.predict(x, verbose=0)
            flattened = embedding.flatten()
            self.cache[image_path] = flattened
            return flattened
        except Exception:
            return None

    def clear_cache(self):
        """Clear the embedding cache."""
        self.cache.clear()


# Global singleton instance
_embedding_model = None


def get_embedding_model() -> EmbeddingModel:
    """Get or create the global embedding model instance."""
    global _embedding_model
    if _embedding_model is None:
        _embedding_model = EmbeddingModel()
    return _embedding_model
