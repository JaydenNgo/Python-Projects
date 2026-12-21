
def closest_int(num: float) -> int:
    """Returns integer closests to input"""
    lower = int(num // 1)
    higher = lower + 1

    low_diff = abs(num-lower)
    high_diff = abs(num-higher)

    if low_diff < high_diff:
        return lower
    return higher

def diffy(num: float) -> float:
    """Returns distance of input from its closest integer"""
    return abs(num - closest_int(num))


usd = 1
hkd = 0.93616
margin = 0.01

def get_smallest_ratio(curr1, curr2, margin):
    remainder = curr2 % 1

    for i in range(1,100):
        val = i * remainder
        print(f"{i}: {val}")
        if diffy(val) < margin:
            return i

get_smallest_ratio(usd, hkd, margin)