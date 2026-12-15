from typing import List

def calculate_image_similarity(image1: List[List[int]], image2: List[List[int]]) -> float:
    total_pixels = 0
    matching_pixels = 0
    
    for row1, row2 in zip(image1, image2):
        for val1, val2 in zip(row1, row2):
            total_pixels += 1
            if val1 == val2:
                matching_pixels += 1
    
    if total_pixels == 0:
        return 0.0
        
    similarity = (matching_pixels / total_pixels) * 100
    return round(similarity, 2)