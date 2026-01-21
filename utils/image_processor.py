import cv2
import numpy as np
from PIL import Image

def apply_grayscale(image_path, output_path):
    """
    Convert image to grayscale
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Convert back to BGR for consistency
        gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        
        # Save processed image
        cv2.imwrite(output_path, gray_bgr)
        return True
        
    except Exception as e:
        print(f"Error in apply_grayscale: {str(e)}")
        return False

def apply_sepia(image_path, output_path):
    """
    Apply sepia tone effect to image
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Convert BGR to RGB for processing
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Sepia transformation matrix
        sepia_matrix = np.array([[0.393, 0.769, 0.189],
                                  [0.349, 0.686, 0.168],
                                  [0.272, 0.534, 0.131]])
        
        # Apply sepia effect
        sepia_img = cv2.transform(img_rgb, sepia_matrix)
        
        # Clip values to valid range [0, 255]
        sepia_img = np.clip(sepia_img, 0, 255).astype(np.uint8)
        
        # Convert back to BGR for saving
        sepia_bgr = cv2.cvtColor(sepia_img, cv2.COLOR_RGB2BGR)
        
        # Save processed image
        cv2.imwrite(output_path, sepia_bgr)
        return True
        
    except Exception as e:
        print(f"Error in apply_sepia: {str(e)}")
        return False

def apply_invert(image_path, output_path):
    """
    Invert image colors (negative effect)
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Invert colors using bitwise NOT
        inverted = cv2.bitwise_not(img)
        
        # Save processed image
        cv2.imwrite(output_path, inverted)
        return True
        
    except Exception as e:
        print(f"Error in apply_invert: {str(e)}")
        return False

def apply_blur(image_path, output_path, kernel_size=15):
    """
    Apply Gaussian blur to image
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
        kernel_size: Size of Gaussian kernel (must be odd)
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Ensure kernel size is odd
        if kernel_size % 2 == 0:
            kernel_size += 1
        
        # Apply Gaussian blur
        blurred = cv2.GaussianBlur(img, (kernel_size, kernel_size), 0)
        
        # Save processed image
        cv2.imwrite(output_path, blurred)
        return True
        
    except Exception as e:
        print(f"Error in apply_blur: {str(e)}")
        return False

def apply_sharpen(image_path, output_path):
    """
    Sharpen image using kernel filter
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Sharpening kernel
        kernel = np.array([[-1, -1, -1],
                          [-1,  9, -1],
                          [-1, -1, -1]])
        
        # Apply sharpening filter
        sharpened = cv2.filter2D(img, -1, kernel)
        
        # Save processed image
        cv2.imwrite(output_path, sharpened)
        return True
        
    except Exception as e:
        print(f"Error in apply_sharpen: {str(e)}")
        return False

def apply_cartoon(image_path, output_path, edge_strength=8.2, smoothing=4.5):
    """
    Apply cartoon effect using edge detection and bilateral filtering
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
        edge_strength: Strength of edge detection
        smoothing: Amount of smoothing
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Apply bilateral filter for smoothing while keeping edges sharp
        num_iterations = int(smoothing)
        for _ in range(num_iterations):
            img = cv2.bilateralFilter(img, 9, 75, 75)
        
        # Convert to grayscale for edge detection
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Apply median blur to reduce noise
        gray = cv2.medianBlur(gray, 7)
        
        # Detect edges using adaptive threshold
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, 
                                      cv2.THRESH_BINARY, 9, int(edge_strength))
        
        # Convert edges to BGR
        edges_colored = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        
        # Combine edges with smoothed image
        cartoon = cv2.bitwise_and(img, edges_colored)
        
        # Save processed image
        cv2.imwrite(output_path, cartoon)
        return True
        
    except Exception as e:
        print(f"Error in apply_cartoon: {str(e)}")
        return False

def apply_sketch(image_path, output_path):
    """
    Apply pencil sketch effect
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Invert the grayscale image
        inverted = cv2.bitwise_not(gray)
        
        # Apply Gaussian blur
        blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
        
        # Invert the blurred image
        inverted_blur = cv2.bitwise_not(blurred)
        
        # Create pencil sketch by dividing grayscale by inverted blur
        sketch = cv2.divide(gray, inverted_blur, scale=256.0)
        
        # Convert to BGR for consistency
        sketch_bgr = cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)
        
        # Save processed image
        cv2.imwrite(output_path, sketch_bgr)
        return True
        
    except Exception as e:
        print(f"Error in apply_sketch: {str(e)}")
        return False

def apply_edge_detection(image_path, output_path, method='canny'):
    """
    Apply edge detection using specified method
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
        method: Edge detection method ('canny' or 'laplacian')
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Apply Gaussian blur to reduce noise
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        if method == 'laplacian':
            # Apply Laplacian edge detection
            laplacian = cv2.Laplacian(blurred, cv2.CV_64F)
            # Convert to absolute values and scale to 0-255
            edges = np.absolute(laplacian)
            edges = np.uint8(edges)
        else:  # default to canny
            # Apply Canny edge detection
            edges = cv2.Canny(blurred, 50, 150)
        
        # Convert to BGR for consistency
        edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        
        # Save processed image
        cv2.imwrite(output_path, edges_bgr)
        return True
        
    except Exception as e:
        print(f"Error in apply_edge_detection: {str(e)}")
        return False

def apply_brightness(image_path, output_path, value=0):
    """
    Adjust image brightness
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
        value: Brightness adjustment value (-100 to 100)
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Convert to float for processing
        img_float = img.astype(np.float32)
        
        # Add brightness value
        adjusted = img_float + value
        
        # Clip values to valid range [0, 255]
        adjusted = np.clip(adjusted, 0, 255).astype(np.uint8)
        
        # Save processed image
        cv2.imwrite(output_path, adjusted)
        return True
        
    except Exception as e:
        print(f"Error in apply_brightness: {str(e)}")
        return False

def apply_contrast(image_path, output_path, value=1.0):
    """
    Adjust image contrast
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
        value: Contrast adjustment value (0.5 to 3.0)
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Convert to float for processing
        img_float = img.astype(np.float32)
        
        # Apply contrast adjustment
        adjusted = img_float * value
        
        # Clip values to valid range [0, 255]
        adjusted = np.clip(adjusted, 0, 255).astype(np.uint8)
        
        # Save processed image
        cv2.imwrite(output_path, adjusted)
        return True
        
    except Exception as e:
        print(f"Error in apply_contrast: {str(e)}")
        return False

def apply_resize(image_path, output_path, width, height):
    """
    Resize image to specified dimensions
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
        width: Target width
        height: Target height
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Resize image
        resized = cv2.resize(img, (int(width), int(height)), interpolation=cv2.INTER_AREA)
        
        # Save processed image
        cv2.imwrite(output_path, resized)
        return True
        
    except Exception as e:
        print(f"Error in apply_resize: {str(e)}")
        return False

def apply_rotate(image_path, output_path, angle):
    """
    Rotate image by specified angle
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
        angle: Rotation angle (90, 180, 270)
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        angle = int(angle)
        
        # Rotate image based on angle
        if angle == 90:
            rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
        elif angle == 180:
            rotated = cv2.rotate(img, cv2.ROTATE_180)
        elif angle == 270:
            rotated = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
        else:
            # For other angles, use getRotationMatrix2D
            height, width = img.shape[:2]
            center = (width // 2, height // 2)
            matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
            rotated = cv2.warpAffine(img, matrix, (width, height))
        
        # Save processed image
        cv2.imwrite(output_path, rotated)
        return True
        
    except Exception as e:
        print(f"Error in apply_rotate: {str(e)}")
        return False

def apply_crop(image_path, output_path, x, y, width, height):
    """
    Crop image to specified region
    
    Args:
        image_path: Path to input image
        output_path: Path to save processed image
        x: X coordinate of top-left corner
        y: Y coordinate of top-left corner
        width: Width of crop region
        height: Height of crop region
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            return False
        
        # Convert to integers
        x, y, width, height = int(x), int(y), int(width), int(height)
        
        # Get image dimensions
        img_height, img_width = img.shape[:2]
        
        # Ensure crop region is within image bounds
        x = max(0, min(x, img_width - 1))
        y = max(0, min(y, img_height - 1))
        width = min(width, img_width - x)
        height = min(height, img_height - y)
        
        # Crop image
        cropped = img[y:y+height, x:x+width]
        
        # Save processed image
        cv2.imwrite(output_path, cropped)
        return True
        
    except Exception as e:
        print(f"Error in apply_crop: {str(e)}")
        return False

