import re
import traceback
import ast
from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.dml.color import RGBColor

def validate_code_safety(code: str):
    """
    Checks if the code contains dangerous imports.
    """
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return # exec will catch this

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                base_module = alias.name.split('.')[0]
                if base_module in ['os', 'subprocess', 'sys', 'shutil']:
                    raise ValueError(f"Unsafe import detected: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                base_module = node.module.split('.')[0]
                if base_module in ['os', 'subprocess', 'sys', 'shutil']:
                     raise ValueError(f"Unsafe import detected: {node.module}")

def extract_code_block(text: str) -> str:
    """
    Extracts the Python code block from a markdown-formatted string.
    """
    # Look for ```python ... ``` or just ``` ... ```
    pattern = r"```(?:python)?\s*(.*?)```"
    match = re.search(pattern, text, re.DOTALL)
    if match:
        return match.group(1).strip()
    
    # If no markdown block, return text as is (assuming it's raw code)
    # But clean up leading/trailing whitespace
    return text.strip()

def render_pptx(code_str: str, output_file: str):
    """
    Executes the given python-pptx code string and saves the result to output_file.
    """
    # Clean the code
    code = extract_code_block(code_str)
    
    # Validate
    try:
        validate_code_safety(code)
    except ValueError as e:
        raise RuntimeError(f"Code validation failed: {e}")

    # Prepare execution environment
    # We pass necessary classes to avoid import errors if the LLM forgets them,
    # although the prompt instructs to import them.
    exec_globals = {
        "Presentation": Presentation,
        "Inches": Inches,
        "Pt": Pt,
        "Cm": Cm,
        "RGBColor": RGBColor,
    }
    
    # Capture local variables
    exec_locals = {}
    
    try:
        exec(code, exec_globals, exec_locals)
    except Exception as e:
        print(f"Error executing generated code:\n{e}")
        traceback.print_exc()
        raise RuntimeError("Failed to execute generated PPTX code.")
    
    # Check for 'prs' object in locals
    if 'prs' in exec_locals:
        prs = exec_locals['prs']
    elif 'prs' in exec_globals: # Just in case it leaked to globals
        prs = exec_globals['prs']
    else:
        # If no 'prs' found, maybe the code didn't assign it to 'prs'. 
        # We can look for any object that looks like a Presentation (has a save method).
        for val in exec_locals.values():
            if hasattr(val, 'save') and hasattr(val, 'slides'):
                prs = val
                break
        else:
             raise RuntimeError("Executed code did not produce a 'prs' (Presentation) object.")

    # Save
    try:
        prs.save(output_file)
        print(f"Presentation saved to {output_file}")
    except Exception as e:
        raise RuntimeError(f"Failed to save presentation: {e}")
