def first_yes(lo, hi, is_yes):
    while lo < hi:
        mid = (lo + hi) // 2
        if is_yes(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo