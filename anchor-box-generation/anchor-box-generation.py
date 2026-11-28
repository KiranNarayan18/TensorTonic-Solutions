import math

def generate_anchors(feature_size: int, image_size: float, scales: list[float], aspect_ratios: list[float]) -> list[list[float]]:
    """
    Returns a list of [x1, y1, x2, y2] anchor boxes.
    """
    # Write code here
    res = []
    stride = image_size / feature_size

    for i in range(feature_size):
        cy = (i+0.5) * stride
        for j in range(feature_size):            
            cx = (j+0.5) * stride

            for a in scales:
                for b in aspect_ratios:
                    w = a * math.sqrt(b)
                    h = a / math.sqrt(b)

                    res.append([cx - w/2, cy - h/2, cx + w/2, cy + h/2])
    return res