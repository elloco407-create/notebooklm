from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from typing import Optional
import io
import logging
from .models import PageLayout, LayoutItem

class RenderingExpert:
    """
    Interface for Rendering logic.
    """
    def render(self, layout: PageLayout, output_path: str, template_path: Optional[str] = None):
        """
        Generates the PPTX file.
        """
        raise NotImplementedError

class PPTXRenderer(RenderingExpert):
    """
    Uses python-pptx to generate slides.
    """
    def render(self, layout: PageLayout, output_path: str, template_path: Optional[str] = None):
        try:
            if template_path:
                prs = Presentation(template_path)
            else:
                prs = Presentation() # Default blank presentation

            # Add a slide
            # Layout index 6 is typically a blank slide in the default template
            slide_layout = prs.slide_layouts[6]
            slide = prs.slides.add_slide(slide_layout)

            # We need to map pixel coordinates to Inches.
            # python-pptx works in English Metric Units (EMU) or Inches.
            # PowerPoint default slide size is 10x7.5 inches (4:3) or 13.33x7.5 inches (16:9).
            # The layout analysis gave us pixel coordinates.
            # We must determine the scale factor.

            # Assume the input image/PDF size is the "reference" size.
            # Scale factor = PPT_Width_Inches / Page_Width_Pixels

            # Let's set the presentation size to match aspect ratio if we can,
            # or force fit to standard 16:9 (13.333 in x 7.5 in).

            # Default python-pptx is 4:3 (10x7.5). Let's change to 16:9 for modern feel.
            prs.slide_width = Inches(13.333)
            prs.slide_height = Inches(7.5)

            scale_x = prs.slide_width / layout.page_width
            scale_y = prs.slide_height / layout.page_height

            logging.info(f"Rendering Slide. Scale X: {scale_x}, Scale Y: {scale_y}")

            for item in layout.items:
                left = item.bbox.x0 * scale_x
                top = item.bbox.y0 * scale_y
                width = item.bbox.width * scale_x
                height = item.bbox.height * scale_y

                if item.type == "title":
                    # Create a title shape
                    title_shape = slide.shapes.add_textbox(left, top, width, height)
                    tf = title_shape.text_frame
                    p = tf.add_paragraph()
                    p.text = item.content if item.content else "Title Placeholder"
                    p.font.size = Pt(32)
                    p.font.bold = True

                elif item.type == "text" or item.type == "body":
                    # Create a text box
                    tx_box = slide.shapes.add_textbox(left, top, width, height)
                    tf = tx_box.text_frame
                    tf.word_wrap = True

                    if item.content:
                        for line in item.content.split('\n'):
                            p = tf.add_paragraph()
                            p.text = line.strip()
                            p.font.size = Pt(18)
                    else:
                        p = tf.add_paragraph()
                        p.text = "Text Placeholder"

                elif (item.type == "figure" or item.type == "image") and item.image_data:
                    # Add image
                    image_stream = io.BytesIO(item.image_data)
                    slide.shapes.add_picture(image_stream, left, top, width, height)

                elif item.type == "footer":
                     # Create a footer shape
                    footer_shape = slide.shapes.add_textbox(left, top, width, height)
                    tf = footer_shape.text_frame
                    p = tf.add_paragraph()
                    p.text = item.content if item.content else ""
                    p.font.size = Pt(10)
                    # p.font.color.rgb = None # Default color

            prs.save(output_path)
            logging.info(f"Saved PPTX to {output_path}")

        except Exception as e:
            logging.error(f"Error rendering PPTX: {e}")
            raise e
