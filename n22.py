def fractal_print(obj, depth=0):
    if depth == 0:
        result = "["
        for i, item in enumerate(obj):
            if i > 0:
                result += ", "
            if item is obj:
                if depth < 1:
                    result += "[" + fractal_print(item, depth + 1) + "]"
                else:
                    result += "[. . .]"
            else:
                result += str(item)
        result += "]"
        print(result)
        return result
    else:
        result = ""
        for i, item in enumerate(obj):
            if i > 0:
                result += ", "
            if item is obj:
                result += "[. . .]"
            else:
                result += str(item)
        return result