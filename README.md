# Placeholder Image API

A simple Python-based REST API that generates placeholder images based on the URL, providing the same functionality as [placehold.co](https://placehold.co).

## Features

- Generate placeholder images with custom dimensions
- Support for PNG and JPEG formats
- Customizable background and text colors
- Clean, simple URL patterns
- Displays image dimensions as text overlay

## Installation

1. Clone the repository:
```bash
git clone https://github.com/dterracino/my-first-api.git
cd my-first-api
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## Usage

### URL Pattern

```
/[WIDTH]x[HEIGHT]/[BG_COLOR]/[TEXT_COLOR].[FORMAT]
```

- **WIDTH**: Image width in pixels (1-4000)
- **HEIGHT**: Image height in pixels (1-4000)
- **BG_COLOR**: Background color in hex format without # (optional, default: CCCCCC)
- **TEXT_COLOR**: Text color in hex format without # (optional, default: 969696)
- **FORMAT**: Image format - `png` or `jpeg` (optional, default: png)

### Examples

#### Basic Usage
```
/600x400
```
Generates a 600x400 PNG image with default gray colors.

#### Specify Format
```
/600x400.jpeg
```
Generates a 600x400 JPEG image.

#### Custom Background Color
```
/600x400/FF0000
```
Generates a 600x400 image with a red background.

#### Custom Background and Text Color
```
/600x400/000000/FFFFFF
```
Generates a 600x400 image with a black background and white text.

#### All Options Combined
```
/600x400/0066CC/FFFFFF.jpeg
```
Generates a 600x400 JPEG image with a blue background and white text.

### More Examples

```
/300x200
/800x600.png
/400x400/FF6B6B
/500x300/4ECDC4/FFFFFF
/1200x630/1A1A1A/FFFFFF.jpeg
```

## API Documentation

Visit the root URL (`/`) in your browser to see the interactive documentation with live examples.

## Technologies Used

- **Flask**: Web framework for Python
- **Pillow**: Python Imaging Library for image generation

## License

This project is open source and available under the MIT License.
