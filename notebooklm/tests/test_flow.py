import sys
import os
import pytest

# Add src to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.ppt_renderer import render_pptx
from src.llm_client import get_slide_code

def test_mock_flow():
    code = get_slide_code("dummy", mock=True)
    assert "prs = Presentation()" in code

    output_file = "test_output.pptx"
    if os.path.exists(output_file):
        os.remove(output_file)

    render_pptx(code, output_file)

    assert os.path.exists(output_file)
    os.remove(output_file)

def test_unsafe_code():
    unsafe_code = """
import os
print(os.listdir('.'))
    """
    with pytest.raises(RuntimeError, match="Code validation failed: Unsafe import detected: os"):
        render_pptx(unsafe_code, "output.pptx")

def test_unsafe_code_from():
    unsafe_code = """
from subprocess import call
call(['ls'])
    """
    with pytest.raises(RuntimeError, match="Code validation failed: Unsafe import detected: subprocess"):
        render_pptx(unsafe_code, "output.pptx")

def test_unsafe_code_submodule():
    unsafe_code = """
import os.path
print(os.path.join('a', 'b'))
    """
    with pytest.raises(RuntimeError, match="Code validation failed: Unsafe import detected: os.path"):
        render_pptx(unsafe_code, "output.pptx")
