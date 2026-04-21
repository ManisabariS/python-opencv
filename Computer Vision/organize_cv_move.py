import os
import shutil
root = os.path.abspath(os.path.dirname(__file__))
folders = {
    'Edge Detection': [
        'canny_edge_detection.py', 'laplacian_edge_detection.py', 'sobel_edge_detection.py', 'sobel_2.py', 'EDGE_DETECTION_DIA_MEASURE.py'
    ],
    'Histogram and Enhancement': [
        'histogram.py', 'clahe_histogram.py', 'gamma.py', 'gammatable.py', 'normalization.py', 'standard_deviation.py'
    ],
    'Thresholding and Contours': [
        'THRESH_ADAPTIVE.py', 'THRESH_BINARY.py', 'contour_property.py', 'CONTOURS.py', 'width_length_contour.py', 'color_thresholding.py', 'boolean_indexing.py', 'centroid.py'
    ],
    'Morphology': [
        'erotion.py', 'morph_rect.py'
    ],
    'Segmentation': [
        'watershed_segmentation.py', 'background_subtraction.py'
    ],
    'Template Matching': [
        'adv_temp_matching.py', 'multiple_template_matching.py', 'temp_match_multiple_templates.py', 'temp_match_water_bottle.py', 'template_matching.py', 'real_time_temp_matching.py', 'temp_match_multiple_cams.py'
    ],
    'ROI': [
        'roi.py', 'roi_mask_remove_bg.py', 'project1.py'
    ],
    'Video and Camera': [
        'camera_app.py', 'video_app.py', 'video_camera.py'
    ],
    'Image Transformations': [
        'reshape_image.py', 'resize_crop.py', 'increase_rgb_on_image.py', 'random_color_image.py', 'random_image_500x500.py', 'image_tiles_generator.py'
    ]
}
for folder in folders:
    os.makedirs(os.path.join(root, folder), exist_ok=True)
for folder, files in folders.items():
    for fname in files:
        src = os.path.join(root, fname)
        dst = os.path.join(root, folder, fname)
        if os.path.exists(src):
            shutil.move(src, dst)
            print(f'Moved {fname} -> {folder}')
        else:
            print(f'Not found: {fname}')
