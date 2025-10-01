class Reservation:
    def __init__(self, name, room):
        self.name = name
        self.room = room

reservations = [Reservation('Ville', 101), Reservation('Maija', 103)]

def seq_search_room_object(name, reservations):
    index = 0

    while index < len(reservations):
        if reservations[index].name == name:
            return reservations[index].room
        index += 1

    return -1

print(seq_search_room_object('Maija', reservations))