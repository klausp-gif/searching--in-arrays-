def seq_search(name,students, grades):
    index = 0

    while index < len(students):
        if students[index] == name:
            return students[index] and grades[index]
        index += 1

    return -1

students = ['Alissa', 'Ben', 'Charlie', 'Dianna']
grades = ['B', 'D', 'B', 'A']
print(seq_search('Charlie', students, grades))