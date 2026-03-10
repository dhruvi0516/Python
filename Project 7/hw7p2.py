def are_friends(p1, p2, network):
    """Returns whether p1 and p2 are direct friends."""
    if p1 in network:
        return True if p2 in network[p1] else False

    friends_of_p1 = network[p1]

    if p2 in friends_of_p1:
        return True
    else:
        return False


def find_common_friends(p1, p2, network):
    """Returns a list of names that are common direct friends of p1 and p2."""
    
    if p1 not in network or p2 not in network:
        return []
    friends_of_p1 = network[p1]
    friends_of_p2 = network[p2]

    common_friends = []
    for friend in friends_of_p1:
        if friend in friends_of_p2:
            common_friends.append(friend)
    
    return common_friends


def print_functions(network):
    print("Lucy and George are friends?", are_friends("Lucy", "George", network))
    print("Dan and Frank are friends?", are_friends("Dan", "Frank", network))
    print("Alex and Hanna's common friends:", find_common_friends("Alex", "Hanna", network))
    print("Ben and Dan's common friends:", find_common_friends("Ben", "Dan", network))
    print("Moa and Ben's common friends:", find_common_friends("Moa", "Ben", network))


if __name__ == '__main__':
    network = {
        "Alex": ["Ben", "Dan", "Frank"],
        "Ben": ["Alex", "Dan", "Hanna"],
        "Chris": ["George", "Lucy"],
        "Dan": ["Alex", "Ella", "Hanna", "Ben"],
        "Ella": ["Dan", "Juan"],
        "Frank": ["Alex", "Kim"],
        "George": ["Chris", "Lucy"],
        "Hanna": ["Dan", "Ben", "Kim"],
        "Juan": ["Ella"],
        "Kim": ["Frank", "Hanna"],
        "Lucy": ["Chris", "George", "Moa"],
        "Moa": ["Lucy"],
    }

    print_functions(network)