"""Image grouping and duplicate detection logic."""

import os
from collections.abc import Callable

import numpy as np
from sklearn.metrics.pairwise import cosine_distances

from app.config.settings import (
    AUTO_THRESHOLD_MAX,
    AUTO_THRESHOLD_MEDIAN_OFFSET,
    AUTO_THRESHOLD_MIN,
    MANUAL_THRESHOLD_MAX,
    MANUAL_THRESHOLD_MIN,
)
from app.core.models import get_embedding_model
from app.core.quality import get_quality_scorer


class ImageGrouper:
    """Handles duplicate image detection and grouping."""

    def __init__(self):
        """Initialize the image grouper with model and scorer."""
        self.embedding_model = get_embedding_model()
        self.quality_scorer = get_quality_scorer()
        self.cancel_flag = False

    def set_cancel_flag(self, value: bool):
        """Set the cancellation flag."""
        self.cancel_flag = value

    def compute_embeddings(
        self,
        folder: str,
        status_callback: Callable[[str], None] | None = None,
        progress_callback: Callable[[int, int], None] | None = None,
    ) -> dict[str, np.ndarray]:
        """
        Compute embeddings for all images in a folder.

        Args:
            folder: Path to folder containing images
            status_callback: Optional callback for status updates
            progress_callback: Optional callback for progress updates

        Returns:
            Dictionary mapping filenames to embedding vectors
        """
        self.embedding_model.clear_cache()
        embeddings = {}

        files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
        total = len(files)

        for idx, filename in enumerate(files):
            if self.cancel_flag:
                if status_callback:
                    status_callback("Scan cancelled during embeddings.")
                return embeddings

            path = os.path.join(folder, filename)
            embedding = self.embedding_model.get_embedding(path)

            if embedding is not None:
                embeddings[filename] = embedding

            if status_callback:
                status_callback(f"Embedding {idx + 1}/{total}: {filename}")

            if progress_callback:
                progress_callback(idx + 1, total)

        return embeddings

    def calculate_auto_threshold(self, distances: np.ndarray) -> float:
        """
        Calculate automatic threshold based on distance distribution.

        Args:
            distances: Array of pairwise distances

        Returns:
            Calculated threshold value
        """
        if len(distances) == 0:
            return 0.25

        median = np.median(distances)
        threshold = median + AUTO_THRESHOLD_MEDIAN_OFFSET
        threshold = max(AUTO_THRESHOLD_MIN, min(threshold, AUTO_THRESHOLD_MAX))

        return float(threshold)

    def find_groups(
        self,
        folder: str,
        threshold_mode: str,
        manual_value: float,
        status_callback: Callable[[str], None] | None = None,
        progress_callback: Callable[[int, int], None] | None = None,
    ) -> list[list[str]]:
        """
        Find groups of similar images using CNN embeddings.

        Args:
            folder: Path to folder containing images
            threshold_mode: "Auto" or "Manual"
            manual_value: Manual threshold value (0-100)
            status_callback: Optional callback for status updates
            progress_callback: Optional callback for progress updates

        Returns:
            List of groups, where each group is a list of filenames
        """
        if status_callback:
            status_callback("Starting embedding computation...")
        if progress_callback:
            progress_callback(0, 1)

        # Compute embeddings
        embeddings = self.compute_embeddings(folder, status_callback, progress_callback)

        if self.cancel_flag:
            return []

        filenames = list(embeddings.keys())
        embedding_vectors = np.array([embeddings[name] for name in filenames])

        if len(embedding_vectors) == 0:
            return []

        # Calculate distance matrix
        if status_callback:
            status_callback("Computing distance matrix...")

        dist_matrix = cosine_distances(embedding_vectors, embedding_vectors)

        # Determine threshold
        if threshold_mode == "Auto":
            all_distances = dist_matrix[np.triu_indices(len(filenames), k=1)]
            threshold = self.calculate_auto_threshold(all_distances)
        else:
            alpha = manual_value / 100.0
            threshold = MANUAL_THRESHOLD_MIN + (MANUAL_THRESHOLD_MAX - MANUAL_THRESHOLD_MIN) * alpha

        if status_callback:
            status_callback(f"Grouping images (threshold={threshold:.3f})...")

        # Group similar images
        used = set()
        groups = []
        n = len(filenames)

        for i in range(n):
            if self.cancel_flag:
                if status_callback:
                    status_callback("Scan cancelled during grouping.")
                return []

            if i in used:
                continue

            group_indices = [i]
            used.add(i)

            for j in range(i + 1, n):
                if self.cancel_flag:
                    if status_callback:
                        status_callback("Scan cancelled during grouping.")
                    return []

                if j in used:
                    continue

                if dist_matrix[i, j] <= threshold:
                    group_indices.append(j)
                    used.add(j)

            # Only include groups with more than one image
            if len(group_indices) > 1:
                group = [filenames[k] for k in group_indices]
                groups.append(group)

        if status_callback and not self.cancel_flag:
            status_callback(f"Found {len(groups)} similar groups.")

        return groups

    def pick_best_from_group(self, group: list[str], folder: str) -> str:
        """
        Select the best quality image from a group.

        Args:
            group: List of filenames in the group
            folder: Path to folder containing images

        Returns:
            Filename of the best quality image
        """
        scores = {}
        for filename in group:
            path = os.path.join(folder, filename)
            scores[filename] = self.quality_scorer.calculate_quality_score(path)

        return max(scores, key=scores.get)
