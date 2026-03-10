def get_names_above_threshold(students_scores, threshold):
    l = []
    for i in students_scores:
        if(i[1] >= threshold):
            l.append(i[0])
    return l
students_scores = [("Alice", 85), ("Bob", 70), ("Charlie", 95), ("David", 65)]
threshold = 75
result = get_names_above_threshold(students_scores, threshold)
print(result)
