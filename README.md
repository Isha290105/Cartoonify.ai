# Cartoonify.ai

A professional web-based image editing application that transforms ordinary images into stunning cartoonified artwork using advanced computer vision techniques. Built with Flask and OpenCV, this application offers a suite of powerful image processing filters and effects through an intuitive, modern interface.

## ✨ Features

### Image Processing Capabilities
- **Cartoonification**: Transform photos into cartoon-style artwork with AI-powered edge detection and color quantization
- **Sketch Effect**: Convert images to pencil sketch drawings with adjustable intensity
- **Edge Detection**: Apply Canny or Laplacian edge detection algorithms
- **Color Filters**: Grayscale, Sepia, and Invert color transformations
- **Image Adjustments**: 
  - Brightness and Contrast control
  - Blur and Sharpen effects
  - Resize and Rotate transformations
  - Crop functionality

### User Experience
- **Before/After Comparison**: Toggle view to compare original and processed images
- **Sequential Operations**: Apply multiple filters in succession to build complex effects
- **Real-time Preview**: Instant visual feedback with live image previews
- **Session Management**: Maintain editing history throughout your session
- **Responsive Design**: Modern, professional UI built with Tailwind CSS

## 🛠️ Technology Stack

- **Backend**: Flask 3.1.2 (Python web framework)
- **Image Processing**: OpenCV 4.13, Pillow 12.1, NumPy 2.4
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **Production Server**: Gunicorn 21.2
- **Deployment**: Render.com (cloud hosting)

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

## 🚀 Installation

### Local Development Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/cartoonify-ai.git
   cd cartoonify-ai
   ```

2. **Create and activate virtual environment**
   
   **Windows:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
   
   **macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create necessary directories**
   ```bash
   mkdir -p static/uploads static/processed
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   
   Open your browser and navigate to: `http://127.0.0.1:5000`

## 📖 Usage Guide

### Basic Workflow

1. **Upload Image**: Click "Choose File" on the homepage and select an image (PNG, JPG, or JPEG)
2. **Apply Filters**: Use the left sidebar to apply color filters, adjustments, or transformations
3. **Cartoonify**: Use the right sidebar to apply cartoon effects or sketch filters
4. **Compare Results**: Toggle between "Before" and "After" tabs to view changes
5. **Continue Editing**: Click "Continue Editing" to apply additional filters to the processed image
6. **Download**: Click the "Download" button in the header to save your edited image

### Sequential Editing

To stack multiple effects:
1. Apply your first filter
2. Click "Continue Editing" button
3. Apply additional filters - each will build upon the previous result

### Start Over

Click "Start Over" in the header to clear your session and begin with a new image.

## 🌐 Deployment

### Deploy to Render.com (Free)

1. **Push code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Create Render account**
   - Visit [render.com](https://render.com)
   - Sign up using your GitHub account

3. **Deploy web service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure settings:
     - **Name**: `cartoonify-ai`
     - **Environment**: `Python 3`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app`
     - **Instance Type**: `Free`
   - Click "Create Web Service"

4. **Wait for deployment** (5-7 minutes)
   - Your app will be live at: `https://cartoonify-ai.onrender.com`

### Environment Variables (Optional)

For production, set a secure secret key:
- In Render dashboard → Environment tab
- Add variable: `SECRET_KEY` = `your-secure-random-string`

## 📁 Project Structure

```
cartoonify-ai/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── Procfile               # Deployment configuration
├── render.yaml            # Render.com settings
├── .gitignore             # Git exclusions
├── README.md              # Documentation
├── static/
│   ├── uploads/           # User uploaded images
│   └── processed/         # Processed output images
├── templates/
│   ├── index.html         # Homepage/upload interface
│   └── editor.html        # Main editing interface
└── utils/
    └── image_processor.py # Image processing functions
```

## 🔧 Configuration

Key configuration variables in `app.py`:

```python
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['PROCESSED_FOLDER'] = 'static/processed'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg'}
```

## 🎨 Design System

### Color Palette
- **Dark Charcoal**: `#121212` (Background)
- **Coral Vibrant**: `#FF7F50` (Primary accent)
- **Teal Neon**: `#4FD1C5` (Secondary accent)

### Typography
- **Primary Font**: Outfit (Bold, extrabold weights)
- **Secondary Font**: Inter (UI elements)

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🐛 Known Issues

- Large images (>16MB) cannot be uploaded due to file size restrictions
- Processing very high-resolution images may take longer

## 🔮 Future Enhancements

- [ ] Batch image processing
- [ ] Additional export formats (WebP, TIFF)
- [ ] Custom filter presets
- [ ] User accounts and saved projects
- [ ] Advanced color grading tools
- [ ] AI-powered background removal

## 📧 Contact

For questions, issues, or feedback, please open an issue on GitHub.

## 🙏 Acknowledgments

- OpenCV community for excellent computer vision libraries
- Flask framework for robust web application foundation
- Tailwind CSS for modern UI components

---

**Built with ❤️ using Python, Flask, and OpenCV**
