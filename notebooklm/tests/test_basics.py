import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.image_utils import encode_image_to_base64
from src.ppt_renderer import extract_code_block
from PIL import Image
import io

def test_extract_code_block():
    text = "Here is code:\n```python\nprint('hello')\n```"
    assert extract_code_block(text) == "print('hello')"
    
    text2 = "print('hello')"
    assert extract_code_block(text2) == "print('hello')"

def test_encode_image():
    # Create a dummy image
    img = Image.new('RGB', (10, 10), color = 'red')
    b64 = encode_image_to_base64(img)
    assert isinstance(b64, str)
    assert len(b64) > 0

if __name__ == "__main__":
    test_extract_code_block()
    test_encode_image()
    print("Basic tests passed!")
