def seq_search_room(name,names,rooms):
    index = 0

    while index < len(names):
        if names[index] == name:
            return rooms[index]
        index += 1

    return -1

names = ['Ville', 'Maija']
rooms= [101, 103]
print(seq_search_room('Maija', names, rooms))