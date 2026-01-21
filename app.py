from flask import Flask, render_template, request, redirect, url_for, send_file, session, flash
import os
import time
from datetime import datetime, timedelta
from werkzeug.utils import secure_filename
from utils.image_processor import (
    apply_grayscale, 
    apply_sepia, 
    apply_invert,
    apply_blur,
    apply_sharpen,
    apply_cartoon,
    apply_sketch,
    apply_edge_detection,
    apply_brightness,
    apply_contrast,
    apply_resize,
    apply_rotate,
    apply_crop
)

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'  # Required for session and flash
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['PROCESSED_FOLDER'] = 'static/processed'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg'}

# Create necessary folders
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['PROCESSED_FOLDER'], exist_ok=True)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def cleanup_old_files(max_age_hours=1):
    """Delete files older than max_age_hours from uploads and processed folders"""
    try:
        current_time = time.time()
        max_age_seconds = max_age_hours * 3600
        deleted_count = 0
        
        # Clean uploads folder
        for filename in os.listdir(app.config['UPLOAD_FOLDER']):
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            if os.path.isfile(filepath):
                file_age = current_time - os.path.getmtime(filepath)
                if file_age > max_age_seconds:
                    os.remove(filepath)
                    deleted_count += 1
        
        # Clean processed folder
        for filename in os.listdir(app.config['PROCESSED_FOLDER']):
            filepath = os.path.join(app.config['PROCESSED_FOLDER'], filename)
            if os.path.isfile(filepath):
                file_age = current_time - os.path.getmtime(filepath)
                if file_age > max_age_seconds:
                    os.remove(filepath)
                    deleted_count += 1
        
        return deleted_count
    except Exception as e:
        print(f"Error during cleanup: {str(e)}")
        return 0

@app.route('/')
def index():
    """Home page - show upload form"""
    # Cleanup old files on home page visit
    cleanup_old_files()
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    """Handle file upload with validation"""
    try:
        # Check if file is in request
        if 'image' not in request.files:
            flash('No file part in the request', 'error')
            return redirect(url_for('index'))
        
        file = request.files['image']
        
        # Check if user selected a file
        if file.filename == '':
            flash('No file selected. Please choose an image.', 'error')
            return redirect(url_for('index'))
        
        # Validate file extension
        if not allowed_file(file.filename):
            flash('Invalid file type. Only JPEG, JPG, and PNG files are allowed.', 'error')
            return redirect(url_for('index'))
        
        # Secure the filename and save
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Save the file
        file.save(filepath)
        
        # Store filename in session for workflow tracking
        session['uploaded_filename'] = filename
        session['current_image'] = filename
        session['original_image'] = filename
        
        flash('Image uploaded successfully!', 'success')
        return redirect(url_for('editor', filename=filename))
        
    except Exception as e:
        flash(f'Error uploading file: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/editor/<filename>')
def editor(filename):
    """Display editor page with uploaded image"""
    # Check if there's a processed image to use as base (for sequential operations)
    processed = request.args.get('processed')
    if processed:
        # Use the processed image as the current working image
        filename = processed
    
    # Check in uploads folder first
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    image_folder = 'uploads'
    
    # If not found, check in processed folder
    if not os.path.exists(filepath):
        filepath = os.path.join(app.config['PROCESSED_FOLDER'], filename)
        image_folder = 'processed'
    
    # Check if file exists
    if not os.path.exists(filepath):
        flash('Image file not found. Please upload again.', 'error')
        return redirect(url_for('index'))
    
    return render_template('editor.html', filename=filename, image_folder=image_folder)

@app.route('/process', methods=['POST'])
def process():
    """Process image with selected filter"""
    try:
        filename = request.form.get('filename')
        filter_type = request.form.get('filter_type')
        
        if not filename or not filter_type:
            flash('Missing filename or filter type', 'error')
            return redirect(url_for('index'))
        
        # Get source image path (check both folders)
        src = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(src):
            src = os.path.join(app.config['PROCESSED_FOLDER'], filename)
        
        if not os.path.exists(src):
            flash('Source image not found', 'error')
            return redirect(url_for('index'))
        
        # Create processed filename
        name, ext = os.path.splitext(filename)
        processed_filename = f'{name}_{filter_type}{ext}'
        dst = os.path.join(app.config['PROCESSED_FOLDER'], processed_filename)
        
        # Apply the selected filter with parameters
        success = False
        
        if filter_type == 'grayscale':
            success = apply_grayscale(src, dst)
        elif filter_type == 'sepia':
            success = apply_sepia(src, dst)
        elif filter_type == 'invert':
            success = apply_invert(src, dst)
        elif filter_type == 'blur':
            kernel_size = int(request.form.get('kernel_size', 15))
            success = apply_blur(src, dst, kernel_size)
        elif filter_type == 'sharpen':
            success = apply_sharpen(src, dst)
        elif filter_type == 'cartoon':
            edge_strength = float(request.form.get('edge_strength', 8.2))
            smoothing = float(request.form.get('smoothing', 4.5))
            success = apply_cartoon(src, dst, edge_strength, smoothing)
        elif filter_type == 'sketch':
            success = apply_sketch(src, dst)
        elif filter_type == 'edge':
            method = request.form.get('method', 'canny')
            success = apply_edge_detection(src, dst, method)
        elif filter_type == 'brightness':
            value = int(request.form.get('value', 0))
            success = apply_brightness(src, dst, value)
        elif filter_type == 'contrast':
            value = float(request.form.get('value', 1.0))
            success = apply_contrast(src, dst, value)
        elif filter_type == 'resize':
            width = int(request.form.get('width', 800))
            height = int(request.form.get('height', 600))
            success = apply_resize(src, dst, width, height)
        elif filter_type == 'rotate':
            angle = request.form.get('angle', request.form.get('value', 90))
            success = apply_rotate(src, dst, angle)
        elif filter_type == 'crop':
            x = int(request.form.get('x', 0))
            y = int(request.form.get('y', 0))
            width = int(request.form.get('width', 500))
            height = int(request.form.get('height', 500))
            success = apply_crop(src, dst, x, y, width, height)
        else:
            flash(f'Unknown filter type: {filter_type}', 'error')
            return redirect(url_for('editor', filename=filename))
        
        if not success:
            flash(f'Failed to apply {filter_type} filter', 'error')
            return redirect(url_for('editor', filename=filename))
        
        session['processed_image'] = processed_filename
        flash(f'{filter_type.capitalize()} filter applied successfully!', 'success')
        # Show before (input=filename) and after (output=processed_filename)
        return redirect(url_for('editor', filename=filename, processed=processed_filename))
    
    except Exception as e:
        flash(f'Error processing image: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/download/<filename>')
def download(filename):
    """Download processed image"""
    try:
        filepath = os.path.join(app.config['PROCESSED_FOLDER'], filename)
        
        if not os.path.exists(filepath):
            flash('File not found', 'error')
            return redirect(url_for('index'))
        
        return send_file(filepath, as_attachment=True)
    
    except Exception as e:
        flash(f'Error downloading file: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/apply_filter/<filter_name>', methods=['POST'])
def apply_filter(filter_name):
    """Apply a specific filter to the image"""
    try:
        filename = request.form.get('filename')
        
        if not filename:
            flash('Missing filename', 'error')
            return redirect(url_for('index'))
        
        # Validate filter name
        valid_filters = ['grayscale', 'sepia', 'invert', 'blur', 'sharpen']
        if filter_name not in valid_filters:
            flash(f'Invalid filter: {filter_name}', 'error')
            return redirect(url_for('editor', filename=filename))
        
        # Get source image path (check both folders)
        src = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(src):
            src = os.path.join(app.config['PROCESSED_FOLDER'], filename)
        
        if not os.path.exists(src):
            flash('Source image not found', 'error')
            return redirect(url_for('index'))
        
        # Create processed filename
        name, ext = os.path.splitext(filename)
        processed_filename = f'{name}_{filter_name}{ext}'
        dst = os.path.join(app.config['PROCESSED_FOLDER'], processed_filename)
        
        # Apply the selected filter
        success = False
        filter_function = {
            'grayscale': apply_grayscale,
            'sepia': apply_sepia,
            'invert': apply_invert,
            'blur': apply_blur,
            'sharpen': apply_sharpen
        }
        
        success = filter_function[filter_name](src, dst)
        
        if not success:
            flash(f'Failed to apply {filter_name} filter', 'error')
            return redirect(url_for('editor', filename=filename))
        
        # Update session with processed image
        session['current_image'] = processed_filename
        session['processed_image'] = processed_filename
        
        flash(f'{filter_name.capitalize()} filter applied successfully!', 'success')
        return redirect(url_for('editor', filename=processed_filename, processed=processed_filename))
    
    except Exception as e:
        flash(f'Error applying filter: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/adjust_brightness', methods=['POST'])
def adjust_brightness():
    """Dedicated route for brightness adjustment"""
    try:
        filename = request.form.get('filename')
        value = int(request.form.get('value', 0))
        
        if not filename:
            flash('Missing filename', 'error')
            return redirect(url_for('index'))
        
        # Get source image
        src = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(src):
            src = os.path.join(app.config['PROCESSED_FOLDER'], filename)
        
        if not os.path.exists(src):
            flash('Source image not found', 'error')
            return redirect(url_for('index'))
        
        # Create output filename
        name, ext = os.path.splitext(filename)
        processed_filename = f'{name}_brightness_{value}{ext}'
        dst = os.path.join(app.config['PROCESSED_FOLDER'], processed_filename)
        
        # Apply brightness adjustment
        success = apply_brightness(src, dst, value)
        
        if not success:
            flash('Failed to adjust brightness', 'error')
            return redirect(url_for('editor', filename=filename))
        
        session['processed_image'] = processed_filename
        flash(f'Brightness adjusted to {value}', 'success')
        return redirect(url_for('editor', filename=filename, processed=processed_filename))
    
    except Exception as e:
        flash(f'Error adjusting brightness: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/adjust_contrast', methods=['POST'])
def adjust_contrast():
    """Dedicated route for contrast adjustment"""
    try:
        filename = request.form.get('filename')
        value = float(request.form.get('value', 1.0))
        
        if not filename:
            flash('Missing filename', 'error')
            return redirect(url_for('index'))
        
        # Get source image
        src = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(src):
            src = os.path.join(app.config['PROCESSED_FOLDER'], filename)
        
        if not os.path.exists(src):
            flash('Source image not found', 'error')
            return redirect(url_for('index'))
        
        # Create output filename
        name, ext = os.path.splitext(filename)
        processed_filename = f'{name}_contrast_{value}{ext}'
        dst = os.path.join(app.config['PROCESSED_FOLDER'], processed_filename)
        
        # Apply contrast adjustment
        success = apply_contrast(src, dst, value)
        
        if not success:
            flash('Failed to adjust contrast', 'error')
            return redirect(url_for('editor', filename=filename))
        
        session['processed_image'] = processed_filename
        flash(f'Contrast adjusted to {value}', 'success')
        return redirect(url_for('editor', filename=filename, processed=processed_filename))
    
    except Exception as e:
        flash(f'Error adjusting contrast: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/edge_detection', methods=['POST'])
def edge_detection_route():
    """Dedicated route for edge detection"""
    try:
        filename = request.form.get('filename')
        method = request.form.get('method', 'canny')
        
        if not filename:
            flash('Missing filename', 'error')
            return redirect(url_for('index'))
        
        # Get source image
        src = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(src):
            src = os.path.join(app.config['PROCESSED_FOLDER'], filename)
        
        if not os.path.exists(src):
            flash('Source image not found', 'error')
            return redirect(url_for('index'))
        
        # Create output filename
        name, ext = os.path.splitext(filename)
        processed_filename = f'{name}_edges_{method}{ext}'
        dst = os.path.join(app.config['PROCESSED_FOLDER'], processed_filename)
        
        # Apply edge detection
        success = apply_edge_detection(src, dst, method)
        
        if not success:
            flash(f'Failed to apply {method} edge detection', 'error')
            return redirect(url_for('editor', filename=filename))
        
        session['processed_image'] = processed_filename
        flash(f'{method.capitalize()} edge detection applied successfully!', 'success')
        return redirect(url_for('editor', filename=filename, processed=processed_filename))
    
    except Exception as e:
        flash(f'Error in edge detection: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/apply_sketch', methods=['POST'])
def apply_sketch_route():
    """Dedicated route for pencil sketch effect"""
    try:
        filename = request.form.get('filename')
        
        if not filename:
            flash('Missing filename', 'error')
            return redirect(url_for('index'))
        
        # Get source image
        src = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(src):
            src = os.path.join(app.config['PROCESSED_FOLDER'], filename)
        
        if not os.path.exists(src):
            flash('Source image not found', 'error')
            return redirect(url_for('index'))
        
        # Create output filename
        name, ext = os.path.splitext(filename)
        processed_filename = f'{name}_sketch{ext}'
        dst = os.path.join(app.config['PROCESSED_FOLDER'], processed_filename)
        
        # Apply sketch effect
        success = apply_sketch(src, dst)
        
        if not success:
            flash('Failed to apply sketch effect', 'error')
            return redirect(url_for('editor', filename=filename))
        
        session['processed_image'] = processed_filename
        flash('Pencil sketch effect applied successfully!', 'success')
        return redirect(url_for('editor', filename=filename, processed=processed_filename))
    
    except Exception as e:
        flash(f'Error applying sketch: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/cartoonify', methods=['POST'])
def cartoonify():
    """Dedicated route for cartoonification with simplified form"""
    try:
        filename = request.form.get('filename')
        edge_strength = float(request.form.get('edge_strength', 8.2))
        smoothing = float(request.form.get('smoothing', 4.5))
        
        if not filename:
            flash('Missing filename', 'error')
            return redirect(url_for('index'))
        
        # Get source image
        src = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if not os.path.exists(src):
            src = os.path.join(app.config['PROCESSED_FOLDER'], filename)
        
        if not os.path.exists(src):
            flash('Source image not found', 'error')
            return redirect(url_for('index'))
        
        # Create output filename
        name, ext = os.path.splitext(filename)
        processed_filename = f'{name}_cartoon{ext}'
        dst = os.path.join(app.config['PROCESSED_FOLDER'], processed_filename)
        
        # Flash processing message
        flash('Processing cartoon effect... This may take a few seconds.', 'info')
        
        # Apply cartoon effect
        success = apply_cartoon(src, dst, edge_strength, smoothing)
        
        if not success:
            flash('Failed to apply cartoon effect', 'error')
            return redirect(url_for('editor', filename=filename))
        
        # Update session with current processed image
        session['current_image'] = processed_filename
        session['processed_image'] = processed_filename
        
        flash('Cartoon effect applied successfully!', 'success')
        return redirect(url_for('editor', filename=filename, processed=processed_filename))
    
    except Exception as e:
        flash(f'Error applying cartoon effect: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/start_over')
def start_over():
    """Clear session and redirect to home - Start Over functionality"""
    session.clear()
    flash('Session cleared. Start with a new image!', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
