"""main"""
def calculate_overlap_area(rect1, rect2):
    """sadsad"""
    x1, y1, w1, h1 = rect1
    x2, y2, w2, h2 = rect2
    inter_w = min(x1 + w1, x2 + w2) - max(x1, x2)
    inter_h = min(y1 + h1, y2 + h2) - max(y1, y2)
    if inter_w > 0 and inter_h > 0:
        return inter_w * inter_h
    return None
def main():
    "main"
    try:
        rect1_data = list(map(int, input().split()))
        rect2_data = list(map(int, input().split()))
        area = calculate_overlap_area(rect1_data, rect2_data)
        if area is not None:
            print(area)
        else:
            print("no overlapping")
    except (EOFError, ValueError):
        pass
main()
