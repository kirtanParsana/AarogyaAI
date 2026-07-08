def glucose_category(glucose):
    if glucose >= 200:
        return 2
    elif glucose >= 140:
        return 1
    else:
        return 0