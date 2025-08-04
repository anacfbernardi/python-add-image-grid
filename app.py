import asyncio
from src.image_grid_drawer import draw_grid_on_image

def main():
    result = draw_grid_on_image(
        image_path="./images/first_image.png",
        canvas_width_cm=12.5,
        canvas_height_cm=21.7,
    )
    print("Output image saved at:", result["output_image_path"])
    print("Adjusted canvas size (cm):", result["adjusted_canvas_size_cm"])
    print("Grid cell size (cm):", result["grid_cell_size_cm"])
    print("Grid spacing X (px):", result["grid_spacing_px_x"])
    print("Grid spacing Y (px):", result["grid_spacing_px_y"])
    print("Original image size (px):", result["original_image_width_px"], "x", result["original_image_height_px"])
    print("Original image size (cm):", result["original_image_width_cm"], "x", result["original_image_height_cm"])
    print("Scale factor (cm):", result["scale_factor cm"])

if __name__ == "__main__":
    main()