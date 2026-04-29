import sys
from PIL import Image

def process_logo(input_path, output_path):
    img = Image.open(input_path).convert("RGBA")
    data = img.getdata()
    
    new_data = []
    # Bright Gold: #FFD700 -> (255, 215, 0)
    golden = (255, 215, 0)
    
    for item in data:
        r, g, b, a = item
        intensity = (r + g + b) // 3
        
        # We want white to be transparent
        # If it's light (intensity > 230), make it completely transparent
        if intensity > 230:
            new_data.append((255, 255, 255, 0))
        else:
            # Make the non-white parts fully opaque bright gold to prevent dullness,
            # or just slightly transparent for anti-aliasing on the edges.
            # Map intensity 0-230 to alpha 255-0
            alpha = int(255 * (1 - (intensity / 230)))
            # Boost alpha to make it more opaque overall
            alpha = min(255, int(alpha * 1.5))
            
            new_data.append((*golden, alpha))
            
    img.putdata(new_data)
    img.save(output_path, "PNG")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python process_logo.py <input> <output>")
        sys.exit(1)
    process_logo(sys.argv[1], sys.argv[2])
