def palindrome(s):
    cleaned = ''.join(s.lower().split())
    if cleaned == cleaned[::-1]:
        return "Палиндром"
    return "Не палиндром"