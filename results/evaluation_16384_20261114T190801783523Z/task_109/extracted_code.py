from typing import List

def calculate_image_similarity(image1: List[List[int]], image2: List[List[int]]) -> float:
    """
    Calculate the similarity percentage between two binary images represented as arrays of 0s and 1s.
    The similarity is determined by the percentage of matching pixel values at corresponding positions in both images.

    Args:
        image1: A matrix of integers (0 or 1) representing the first binary image.
        image2: A matrix of integers (0 or 1) representing the second binary image.

    Returns:
        A float representing the similarity percentage between the two images.

    Examples:
        >>> calculate_image_similarity(np.array([[1, 0, 1], [0, 1, 0], [1, 0, 1]]), np.array([[1, 1, 0], [0, 1, 0], [1, 0, 1]]))
        77.78
        >>> calculate_image_similarity(np.array([[1, 0], [0, 1]]), np.array([[0, 1], [1, 0]]))
        0.0
    """
    if not image1 or not image2:
        return 0.0
    
    rows = len(image1)
    cols = len(image1[0])
    
    matches = 0
    total_pixels = rows * cols
    
    if total_pixels == 0:
        return 0.0
        
    for i in range(rows):
        for j in range(cols):
            if image1[i][j] == image2[i][j]:
                matches += 1
                
    return round((matches / total_pixels) * 100, 2)