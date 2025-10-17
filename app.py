from flask import Flask, send_file, abort
from PIL import Image, ImageDraw, ImageFont
import io
import re

app = Flask(__name__)

def generate_placeholder_image(width, height, bg_color='CCCCCC', text_color='969696', format='png'):
    """
    Generate a placeholder image with specified dimensions and colors.
    
    Args:
        width: Image width in pixels
        height: Image height in pixels
        bg_color: Background color in hex (without #)
        text_color: Text color in hex (without #)
        format: Image format (png or jpeg)
    
    Returns:
        BytesIO object containing the image
    """
    # Convert hex colors to RGB
    bg_rgb = tuple(int(bg_color[i:i+2], 16) for i in (0, 2, 4))
    text_rgb = tuple(int(text_color[i:i+2], 16) for i in (0, 2, 4))
    
    # Create image
    img = Image.new('RGB', (width, height), bg_rgb)
    draw = ImageDraw.Draw(img)
    
    # Add text showing dimensions
    text = f"{width} × {height}"
    
    # Try to use a default font, fallback to basic if not available
    try:
        font_size = min(width, height) // 10
        font_size = max(font_size, 20)  # Minimum font size
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    # Get text bounding box
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Center the text
    x = (width - text_width) // 2
    y = (height - text_height) // 2
    
    draw.text((x, y), text, fill=text_rgb, font=font)
    
    # Save to BytesIO
    img_io = io.BytesIO()
    save_format = 'PNG' if format.lower() == 'png' else 'JPEG'
    img.save(img_io, save_format)
    img_io.seek(0)
    
    return img_io

def validate_color(color):
    """Validate hex color format (6 hex digits)."""
    return bool(re.match(r'^[0-9A-Fa-f]{6}$', color))

def validate_dimension(dim):
    """Validate dimension is a positive integer within reasonable bounds."""
    return 1 <= dim <= 4000

@app.route('/<int:width>x<int:height>')
@app.route('/<int:width>x<int:height>.<format>')
@app.route('/<int:width>x<int:height>/<bg_color>')
@app.route('/<int:width>x<int:height>/<bg_color>.<format>')
@app.route('/<int:width>x<int:height>/<bg_color>/<text_color>')
@app.route('/<int:width>x<int:height>/<bg_color>/<text_color>.<format>')
def placeholder(width, height, bg_color='CCCCCC', text_color='969696', format='png'):
    """
    Generate placeholder image endpoint.
    
    URL patterns:
        /600x400 - 600x400 image with default colors
        /600x400.png - 600x400 PNG image
        /600x400/FF0000 - 600x400 with red background
        /600x400/FF0000.jpeg - 600x400 red background JPEG
        /600x400/FF0000/FFFFFF - 600x400 red background, white text
        /600x400/FF0000/FFFFFF.png - 600x400 red background, white text PNG
    """
    # Validate dimensions
    if not validate_dimension(width) or not validate_dimension(height):
        abort(400, description="Width and height must be between 1 and 4000 pixels")
    
    # Validate colors
    if not validate_color(bg_color):
        abort(400, description="Background color must be 6 hex digits (e.g., FF0000)")
    
    if not validate_color(text_color):
        abort(400, description="Text color must be 6 hex digits (e.g., FFFFFF)")
    
    # Validate format
    format = format.lower()
    if format not in ['png', 'jpeg', 'jpg']:
        abort(400, description="Format must be png or jpeg")
    
    # Normalize jpeg/jpg to jpeg
    if format == 'jpg':
        format = 'jpeg'
    
    # Generate image
    img_io = generate_placeholder_image(width, height, bg_color, text_color, format)
    
    # Determine MIME type
    mime_type = 'image/png' if format == 'png' else 'image/jpeg'
    
    return send_file(img_io, mimetype=mime_type)

@app.route('/')
def index():
    """Home page with API documentation."""
    return """
    <html>
    <head>
        <title>Placeholder Image API</title>
        <style>
            body {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                line-height: 1.6;
            }
            h1 {
                color: #333;
            }
            code {
                background: #f4f4f4;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: 'Courier New', monospace;
            }
            .example {
                margin: 20px 0;
                padding: 15px;
                background: #f9f9f9;
                border-left: 4px solid #007bff;
            }
            img {
                border: 1px solid #ddd;
                margin: 10px 0;
            }
        </style>
    </head>
    <body>
        <h1>Placeholder Image API</h1>
        <p>A simple REST API for generating placeholder images, similar to placehold.co</p>
        
        <h2>Usage</h2>
        <div class="example">
            <h3>Basic Usage</h3>
            <p><code>/600x400</code> - Generate a 600x400 PNG image with default colors</p>
            <img src="/600x400" alt="600x400 placeholder">
        </div>
        
        <div class="example">
            <h3>Specify Format</h3>
            <p><code>/600x400.jpeg</code> - Generate a 600x400 JPEG image</p>
            <img src="/600x400.jpeg" alt="600x400 jpeg placeholder">
        </div>
        
        <div class="example">
            <h3>Custom Background Color</h3>
            <p><code>/600x400/FF0000</code> - Red background (hex color without #)</p>
            <img src="/600x400/FF0000" alt="600x400 red placeholder">
        </div>
        
        <div class="example">
            <h3>Custom Background and Text Color</h3>
            <p><code>/600x400/000000/FFFFFF</code> - Black background with white text</p>
            <img src="/600x400/000000/FFFFFF" alt="600x400 black with white text">
        </div>
        
        <div class="example">
            <h3>All Options Combined</h3>
            <p><code>/600x400/0066CC/FFFFFF.jpeg</code> - Blue background, white text, JPEG format</p>
            <img src="/600x400/0066CC/FFFFFF.jpeg" alt="600x400 blue with white text jpeg">
        </div>
        
        <h2>URL Pattern</h2>
        <p><code>/[WIDTH]x[HEIGHT]/[BG_COLOR]/[TEXT_COLOR].[FORMAT]</code></p>
        <ul>
            <li><strong>WIDTH</strong>: Image width in pixels (1-4000)</li>
            <li><strong>HEIGHT</strong>: Image height in pixels (1-4000)</li>
            <li><strong>BG_COLOR</strong>: Background color in hex (optional, default: CCCCCC)</li>
            <li><strong>TEXT_COLOR</strong>: Text color in hex (optional, default: 969696)</li>
            <li><strong>FORMAT</strong>: Image format - png or jpeg (optional, default: png)</li>
        </ul>
        
        <h2>Examples</h2>
        <ul>
            <li><code>/300x200</code></li>
            <li><code>/800x600.png</code></li>
            <li><code>/400x400/FF6B6B</code></li>
            <li><code>/500x300/4ECDC4/FFFFFF</code></li>
            <li><code>/1200x630/1A1A1A/FFFFFF.jpeg</code></li>
        </ul>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
