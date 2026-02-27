import fitz  # PyMuPDF
from PIL import Image
from typing import List, Tuple, Dict, Any
import io
import logging
from .models import PageLayout, LayoutItem, BBox

class ExtractionExpert:
    """
    Base class for object extraction logic.
    """
    def extract_assets(self, layout: PageLayout, file_path: str, page_number: int = 0) -> PageLayout:
        """
        Updates the LayoutItem objects in the layout with actual image data or refined text content.
        """
        raise NotImplementedError

class PDFAssetExtractor(ExtractionExpert):
    """
    Uses PyMuPDF (fitz) to extract high-quality images directly from PDF XObjects.
    """
    def extract_assets(self, layout: PageLayout, file_path: str, page_number: int = 0) -> PageLayout:
        try:
            doc = fitz.open(file_path)
            page = doc[page_number]

            # Get list of images on the page: (xref, smask, width, height, bpc, colorspace, alt. colorspace, name, filter, referencer)
            # Or use get_images() which returns list of (xref, smask, width, height, bpc, colorspace, alt. colorspace, name, filter)
            image_list = page.get_images(full=True)

            # Map layout items of type 'figure' to PDF images
            for item in layout.items:
                if item.type == "figure" or item.type == "image":
                    self._extract_image_for_item(doc, page, item, image_list)
                elif item.type == "text" or item.type == "title":
                    # Optionally, extract precise text from PDF if layout analysis only gave coordinates
                    # But for now, we assume layout analysis (or OCR) provided content.
                    # If content is missing, we could use page.get_text("text", clip=rect)
                    if not item.content:
                        rect = fitz.Rect(item.bbox.x0, item.bbox.y0, item.bbox.x1, item.bbox.y1)
                        item.content = page.get_text("text", clip=rect)

            doc.close()
            return layout
        except Exception as e:
            logging.error(f"Error in PDF extraction: {e}")
            return layout

    def _extract_image_for_item(self, doc, page, item: LayoutItem, image_list):
        """
        Attempts to find the best matching image from the PDF's XObject list for the given layout item.
        Matching logic: Intersection over Union (IoU) of bounding boxes.
        """
        best_match = None
        max_iou = 0.0

        # In PyMuPDF, images are not always directly retrievable by bbox easily without rendering.
        # However, `page.get_image_rects(xref)` gives the location of an image on the page.

        layout_rect = fitz.Rect(item.bbox.x0, item.bbox.y0, item.bbox.x1, item.bbox.y1)

        for img_info in image_list:
            xref = img_info[0]
            # rects is a list because one image can appear multiple times
            rects = page.get_image_rects(xref)

            for rect in rects:
                # Calculate IoU
                intersection = rect & layout_rect # Intersection rectangle
                if intersection.is_empty:
                    continue

                iou = intersection.get_area() / (rect.get_area() + layout_rect.get_area() - intersection.get_area())

                if iou > max_iou:
                    max_iou = iou
                    best_match = xref

        # Threshold for matching
        if max_iou > 0.1 and best_match:
            # Extract image bytes
            base_image = doc.extract_image(best_match)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"] # png, jpeg, etc.

            item.image_data = image_bytes
            item.image_format = image_ext
            logging.info(f"Extracted image (xref={best_match}) for layout item with IoU {max_iou:.2f}")
        else:
             # Fallback: Render the page region to an image (screenshotting the PDF area)
             # This handles cases where the 'image' is actually composed of vector graphics or many small objects.
             logging.info("No direct XObject match found. Rendering region from page.")
             pix = page.get_pixmap(clip=layout_rect)
             img_data = pix.tobytes("png")
             item.image_data = img_data
             item.image_format = "png"

class ImageAssetExtractor(ExtractionExpert):
    """
    For non-PDF inputs (JPG/PNG). Simply crops the region from the source image.
    """
    def extract_assets(self, layout: PageLayout, file_path: str, page_number: int = 0) -> PageLayout:
        try:
            with Image.open(file_path) as img:
                # Ensure we are working with the original image dimensions
                # The layout coordinates must be relative to this image size.

                for item in layout.items:
                    if item.type == "figure" or item.type == "image":
                        # Crop
                        # PIL uses (left, top, right, bottom)
                        crop_box = (item.bbox.x0, item.bbox.y0, item.bbox.x1, item.bbox.y1)
                        cropped_img = img.crop(crop_box)

                        # Save to bytes
                        img_byte_arr = io.BytesIO()
                        # Use PNG to preserve quality
                        cropped_img.save(img_byte_arr, format='PNG')
                        item.image_data = img_byte_arr.getvalue()
                        item.image_format = 'png'

            return layout

        except Exception as e:
            logging.error(f"Error in Image extraction: {e}")
            return layout
