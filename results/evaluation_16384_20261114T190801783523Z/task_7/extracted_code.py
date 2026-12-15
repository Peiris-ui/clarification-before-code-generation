from typing import List, Tuple

def find_equal_opponents(scores: List[Tuple[int, int, int]]) -> int:
    """Determines the number of pairs of students who are considered "equal opponents". Two students are equal opponents if the difference in each of their subjects' scores (Chinese, Mathematics, English) does not exceed 5, and the total difference in their scores does not exceed 10.
    >>> find_equal_opponents([(90, 90, 90), (85, 95, 90), (80, 100, 91)])
    2
    """
    count = 0
    n = len(scores)
    
    for i in range(n):
        for j in range(i + 1, n):
            s1 = scores[i]
            s2 = scores[j]
            
            # Check if each subject difference is ≤ 5
            chinese_diff = abs(s1[0] - s2[0])
            math_diff = abs(s1[1] - s2[1])
            english_diff = abs(s1[2] - s2[2])
            
            if chinese_diff <= 5 and math_diff <= 5 and english_diff <= 5:
                # Check if total score difference is ≤ 10
                total1 = sum(s1)
                total2 = sum(s2)
                total_diff = abs(total1 - total2)
                
                if total_diff <= 10:
                    count += 1
    
    return count