from flask import Flask, request, jsonify
from flask_cors import CORS
from colorthief import ColorThief
import io
import os

app = Flask(__name__)
CORS(app)

@app.route('/get-colors', methods=['POST'])
def get_colors():
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400

    file = request.files['image']
    image = io.BytesIO(file.read())
    color_thief = ColorThief(image)
    
    # Extract top 6 dominant colors
    palette = color_thief.get_palette(color_count=6)
    
    # Convert RGB tuples to HEX
    hex_palette = ['#%02x%02x%02x' % c for c in palette]
    
    return jsonify({'palette': hex_palette})

if __name__ == '__main__':
    # Use environment variable PORT if provided by Render, default to 10000
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
