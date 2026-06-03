def from_string_to_list(string, container):
    if string:
        numbers = map(int, string.split())
        container.extend(numbers)