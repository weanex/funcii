friends_db = {}

def add_friends(name_of_person, list_of_friends):
    if name_of_person not in friends_db:
        friends_db[name_of_person] = []
    friends_db[name_of_person].extend(list_of_friends)

def are_friends(name_of_person1, name_of_person2):
    return name_of_person2 in friends_db.get(name_of_person1, [])

def print_friends(name_of_person):
    print(" ".join(sorted(friends_db.get(name_of_person, []))))