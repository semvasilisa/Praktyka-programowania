import random
import time

SIZE_H = 20
SIZE_W = 20
ITERATIONS = 100
board  = [[random.choice(['.','O']) for _ in range (SIZE_H)] for _ in range (SIZE_W)]

for wiersz in range (SIZE_H):
    print(board[wiersz])

print("\n")
new_board = [[0 for _ in range (SIZE_H)] for _ in range (SIZE_W)]

for step in range(ITERATIONS):

    sasiedzi = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

    for wiersz in range (SIZE_H):
        for kolumna in range (SIZE_W):
            current = board[wiersz][kolumna]
            count_zywe = 0

            for pair in sasiedzi:
                xs, ys = pair
                if 0<=wiersz+xs<SIZE_H and 0<=kolumna+ys<SIZE_W:
                    if board[wiersz+xs][kolumna+ys] == 'O':
                        count_zywe+=1

            if current == '.':
                if count_zywe == 3:
                    new_board[wiersz][kolumna] = 'O'
                else:
                    new_board[wiersz][kolumna] = '.'
            else:
                if count_zywe == 2 or count_zywe == 3:
                    new_board[wiersz][kolumna] = 'O'
                if count_zywe < 2 or count_zywe >3:
                    new_board[wiersz][kolumna] = '.'

    board=new_board
    print("\n"*3, f"Krok {step+1}")
    for wiersz in range (SIZE_H):
        print(board[wiersz])

    time.sleep(1)
