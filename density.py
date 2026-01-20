def calculate_density(people_count, area_m2):
    if area_m2 == 0:
        return 0
    return round(people_count / area_m2, 2)
