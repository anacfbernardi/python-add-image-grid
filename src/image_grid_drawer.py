
from PIL import Image, ImageDraw
import os

def draw_grid_on_image(image_path, canvas_width_cm, canvas_height_cm, output_path=None):
    # Load the image
    original_image = Image.open(image_path)
    original_width_px, original_height_px = original_image.size

    # I want the script to get the image DPIs
    dpi = original_image.info.get('dpi', (96, 96))
    original_dpi_x, original_dpi_y = dpi

    conversion_factor = 2.54  # cm to inches conversion factor

    # I want the script to get thee image size in cm
    original_width_cm = original_width_px / original_dpi_x * conversion_factor
    original_height_cm = original_height_px / original_dpi_y * conversion_factor

    # Calculate scale factor to fit image into canvas
    scale_factor_width = original_width_cm / canvas_width_cm
    scale_factor_height = original_height_cm / canvas_height_cm
    
    # Use the larger scale factor to ensure image fits within both constraints
    scale_factor = max(scale_factor_width, scale_factor_height)

    # Calculate adjusted canvas size (in cm)
    adjusted_canvas_width_cm = original_width_cm / scale_factor
    adjusted_canvas_height_cm = original_height_cm / scale_factor

    # Create a grid image
    grid_image = original_image.copy()
    draw = ImageDraw.Draw(grid_image)

    # Grid cell size 
    # Calculate grid spacing for both directions
    grid_spacing_px_x = int(scale_factor * original_dpi_x / conversion_factor)
    grid_spacing_px_y = int(scale_factor * original_dpi_y / conversion_factor)
    grid_spacing_cm = scale_factor

    # Draw vertical lines
    x = 0
    while x <= original_width_px:
        draw.line([(x, 0), (x, original_height_px)], fill="cyan", width=1)
        x += grid_spacing_px_x

    # Draw horizontal lines
    y = 0
    while y <= original_height_px:
        draw.line([(0, y), (original_width_px, y)], fill="cyan", width=1)
        y += grid_spacing_px_y

    # Save the output
    if output_path is None:
        base, ext = os.path.splitext(image_path)
        output_path = f"{base}_with_grid{ext}"
    grid_image.save(output_path)

    # Return info
    return {
        "original_image_width_px": original_width_px,
        "original_image_width_cm": original_width_cm,
        "original_image_height_cm": original_height_cm,
        "original_image_height_px": original_height_px,
        "output_image_path": output_path,
        "adjusted_canvas_size_cm": (round(adjusted_canvas_width_cm, 2), round(adjusted_canvas_height_cm, 2)),
        "grid_cell_size_cm": grid_spacing_cm,
        "grid_spacing_px_x": grid_spacing_px_x,
        "grid_spacing_px_y": grid_spacing_px_y,
        "scale_factor cm": scale_factor
    }

