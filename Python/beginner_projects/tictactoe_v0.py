# Created : Thursday 25 September 2025 03:54:13 PM 
# Unfinished buggy version
from tkinter import *
import random
main_menu = Tk()
main_menu.geometry("326x326")
main_menu.title("TIC TAC TOE")
title = Label(main_menu,text="TIC TAC TOE")
title.pack()
def check_win():
    row0 = [[board_map[0],board_map[1],board_map[2]],[board_map[3],board_map[4],board_map[5]],[board_map[6],board_map[7],board_map[8]]]
    diag = [[board_map[0],board_map[4],board_map[8]],[board_map[2],board_map[4],board_map[6]]]
    for i in range(3):
         if row0[i][0].cget('text')==row0[i][1].cget('text')==row0[i][2].cget('text')=='X':
            win = Tk()
            win.geometry('200x200')
            Label(win,text='you win').pack()
            win.mainloop()
        #    main_menu.destroy()
         if row0[0][i].cget('text')==row0[1][i].cget('text')==row0[2][i].cget('text')=='X':
            win = Tk()
            win.geometry('200x200')
            Label(win,text='you win').pack()
            win.mainloop()
            main_menu.destroy()
         if row0[i][0].cget('text') == row0[i][1].cget('text') == row0[i][2].cget('text') == 'O':
             win = Tk()
             win.geometry('200x200')
             Label(win, text='computer win').pack()
             win.mainloop()
             main_menu.destroy()
         if row0[0][i].cget('text') == row0[1][i].cget('text') == row0[2][i].cget('text') == 'O':
             win = Tk()
             win.geometry('200x200')
             Label(win, text='computer wins').pack()
             win.mainloop()
             main_menu.destroy()
    for j in range(2):
        if diag[j][0].cget('text') ==diag[j][1].cget('text') == diag[j][2].cget('text') == 'X':
            win = Tk()
            win.geometry('200x200')
            Label(win, text='you win').pack()
            win.mainloop()
            main_menu.destroy()
        if diag[j][0].cget('text') == diag[j][1].cget('text') == diag[j][2].cget('text') == 'O':
            win = Tk()
            win.geometry('200x200')
            Label(win, text='computer wins').pack()
            win.mainloop()
            main_menu.destroy()

def computer_move():
    try:
        move = random.randint(0,8)
        if board_map[move].cget('state') == 'disabled':
            print("invalid")
            computer_move()
        if board_map[move].cget('state') == 'normal':
            board_map[move].config(text="O", command=None, state='disabled',bg = 'sky blue')
            board_map[move].grid()
            print(move)

    except RecursionError :
        main_menu.destroy()
        draw = Tk()
        draw.geometry("100x100")
        draw.title("TIC TAC TOE")
        Label(draw,text="Its a draw").pack()

def insert_player_move(index):

    board_map[index].config(text="X",state='disabled')
    computer_move()
    check_win()

board_map = []

def board():
    title.destroy()
    start.destroy()
    try:       
        for i in range(9):   
            btn = Button(main_menu,disabledforeground="blue",width=10,height=5,command= lambda a=i: insert_player_move(a))
            if i==0:
                btn.grid(row=0,column=0)
                board_map.append(btn)
            if i==1:
                btn.grid(row=0,column=1)
                board_map.append(btn)
            if i==2:
                btn.grid(row=0,column=2)
                board_map.append(btn)
            if i==3:
                btn.grid(row=1,column=0)
                board_map.append(btn)
            if i==4:
                btn.grid(row=1,column=1)
                board_map.append(btn)
            if i==5:
                btn.grid(row=1,column=2)
                board_map.append(btn)
            if i==6:
                btn.grid(row=2,column=0)
                board_map.append(btn)
            if i==7:
                btn.grid(row=2,column=1)
                board_map.append(btn)
            if i==8:
                btn.grid(row=2,column=2)
                board_map.append(btn)

    except RecursionError:
        main_menu.destroy()
        draw = Tk()
        draw.geometry("100x100")
        draw.title("TIC TAC TOE")
        Label(draw, text="Its a draw").pack()

start = Button(main_menu,text="START",command=board)
start.pack()

main_menu.mainloop()


