from typing import List, Optional, Tuple, Any
from dataclasses import dataclass

@dataclass
class BBox:
    """Bounding box coordinates (x0, y0, x1, y1)."""
    x0: float
    y0: float
    x1: float
    y1: float

    @property
    def width(self) -> float:
        return self.x1 - self.x0

    @property
    def height(self) -> float:
        return self.y1 - self.y0

    @property
    def center(self) -> Tuple[float, float]:
        return ((self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2)

@dataclass
class LayoutItem:
    """Represents an element identified in the layout analysis."""
    type: str  # e.g., "title", "text", "figure", "table", "list", "header", "footer"
    bbox: BBox # Coordinates relative to the page (pixels or points)
    content: Optional[str] = None # Text content if available (for text blocks)
    image_data: Optional[bytes] = None # Extracted image binary (for figures)
    image_format: Optional[str] = None # 'png', 'jpeg', etc.
    original_id: Optional[int] = None # If referencing a PDF object ID

@dataclass
class PageLayout:
    """Represents the complete layout of a single page/slide."""
    page_width: float
    page_height: float
    items: List[LayoutItem]
    page_number: int = 1
