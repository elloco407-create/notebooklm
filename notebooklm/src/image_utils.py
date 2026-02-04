import base64
from io import BytesIO
from typing import List, Union
from PIL import Image
from pdf2image import convert_from_path

def convert_pdf_to_images(pdf_path: str) -> List[Image.Image]:
    """
    Converts a PDF file to a list of PIL Images.
    """
    try:
        images = convert_from_path(pdf_path)
        return images
    except Exception as e:
        raise RuntimeError(f"Failed to convert PDF to images: {e}")

def encode_image_to_base64(image_source: Union[str, Image.Image]) -> str:
    """
    Encodes a PIL Image or an image file path to a Base64 string.
    """
    if isinstance(image_source, str):
        try:
            with open(image_source, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode("utf-8")
        except Exception as e:
            raise RuntimeError(f"Failed to encode image file: {e}")
    elif isinstance(image_source, Image.Image):
        try:
            buffered = BytesIO()
            # Default to PNG for in-memory images to preserve quality/transparency
            image_source.save(buffered, format="PNG")
            return base64.b64encode(buffered.getvalue()).decode("utf-8")
        except Exception as e:
            raise RuntimeError(f"Failed to encode PIL Image: {e}")
    else:
        raise ValueError("Invalid image source. Must be a file path (str) or PIL Image.")
