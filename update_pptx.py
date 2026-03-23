import sys
import re
from pptx import Presentation

def safe_copy_font(old_font, new_font):
    try:
        new_font.name = old_font.name
        new_font.size = old_font.size
        new_font.bold = old_font.bold
        new_font.italic = old_font.italic
        if hasattr(old_font.color, 'rgb') and old_font.color.rgb:
            new_font.color.rgb = old_font.color.rgb
        elif hasattr(old_font.color, 'theme_color') and old_font.color.theme_color:
            new_font.color.theme_color = old_font.color.theme_color
    except Exception as e:
        pass

def replace_text_in_shape(shape):
    if hasattr(shape, "text_frame") and shape.text_frame:
        for paragraph in shape.text_frame.paragraphs:
            full_text = "".join(run.text for run in paragraph.runs)
            
            replaced_text = full_text
            replaced_text = re.sub(r'Prof\.\s*MS\s+Prachi\s+Sorte', 'Prof. Ms Prachi Sorte', replaced_text)
            
            if replaced_text != full_text:
                print(f"Replacing text in shape: {repr(full_text)} -> {repr(replaced_text)}")
                
                # clearing all runs and adding a new one
                p = paragraph
                p.clear()
                run = p.add_run()
                run.text = replaced_text

    if getattr(shape, "has_table", False):
        for row in shape.table.rows:
            for cell in row.cells:
                replace_text_in_shape(cell)
                
    if getattr(shape, "shape_type", None) == 6: # GROUP
        for s in shape.shapes:
            replace_text_in_shape(s)

def replace_text_in_pptx(filename):
    prs = Presentation(filename)
    
    for slide in prs.slides:
        for shape in slide.shapes:
            replace_text_in_shape(shape)
                
    prs.save(filename)
    print("Done replacing.")

if __name__ == "__main__":
    replace_text_in_pptx("Diabetes_Prediction_Presentation.pptx")
