def tic_tac_toe(field):
    for row in field:
        if row[0] == row[1] == row[2] != '-':
            print(f"{row[0]} win")
            return
    for col in range(3):
        if field[0][col] == field[1][col] == field[2][col] != '-':
            print(f"{field[0][col]} win")
            return
    if field[0][0] == field[1][1] == field[2][2] != '-':
        print(f"{field[0][0]} win")
        return
    if field[0][2] == field[1][1] == field[2][0] != '-':
        print(f"{field[0][2]} win")
        return
    print("draw")