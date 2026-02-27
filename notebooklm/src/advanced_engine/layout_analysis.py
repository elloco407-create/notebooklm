from typing import List, Dict, Any, Tuple
import json
import logging
from .models import PageLayout, LayoutItem, BBox

class LayoutAnalyzer:
    """
    Interface for Layout Analysis.
    In a real-world scenario, this would wrap PaddleOCR or Docling.
    """
    def analyze(self, file_path: str, page_number: int = 0) -> PageLayout:
        raise NotImplementedError

class MockLayoutAnalyzer(LayoutAnalyzer):
    """
    Mock implementation returning hardcoded layout data for testing.
    Simulates a typical academic slide: Title, Bullet Points, and an Image.
    """
    def analyze(self, file_path: str, page_number: int = 0) -> PageLayout:
        # Mock dimensions (Standard 16:9 Slide in points: 960x540)
        width, height = 960.0, 540.0

        items = []

        # 1. Title
        items.append(LayoutItem(
            type="title",
            bbox=BBox(50, 40, 900, 100),
            content="Deep Learning for Computer Vision"
        ))

        # 2. Subtitle / Text Block
        items.append(LayoutItem(
            type="text",
            bbox=BBox(50, 120, 500, 400),
            content="• Convolutional Neural Networks (CNNs)\n• Object Detection (YOLO, Faster R-CNN)\n• Semantic Segmentation\n• Vision Transformers (ViT)"
        ))

        # 3. Figure (Image)
        # We will assume there's an image on the right side.
        # In a real scenario, the bounding box comes from the model.
        items.append(LayoutItem(
            type="figure",
            bbox=BBox(550, 120, 900, 400),
            content=None # Image content to be filled by Extraction Expert
        ))

        # 4. Footer
        items.append(LayoutItem(
            type="footer",
            bbox=BBox(50, 500, 900, 530),
            content="CS231n: Convolutional Neural Networks for Visual Recognition"
        ))

        return PageLayout(
            page_width=width,
            page_height=height,
            items=items,
            page_number=page_number
        )

# Example of how a Docling integration might look:
# class DoclingLayoutAnalyzer(LayoutAnalyzer):
#     def analyze(self, file_path: str, page_number: int = 0) -> PageLayout:
#         from docling.document_converter import DocumentConverter
#         converter = DocumentConverter()
#         result = converter.convert(file_path)
#         # ... parse result to LayoutItem ...
