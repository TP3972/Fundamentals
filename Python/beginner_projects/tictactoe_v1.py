from tkinter import *
import random

game_over = False
buttons = [] 
WIN_LINES = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)],
]


main = Tk()
main.title("Tic Tac Toe")
main.geometry("1920x1080")
main.config(bg="#1a0033")

#Main_menu items stored in a frame seperate from main window 
frame = Frame(main,bg="#1a0033")
frame.pack()

#Main Title
start_label = Label(frame,text="TIC TAC TOE",font=("Arial",28),fg="#e6e6e6",bg="#1a0033")
start_label.pack(padx=130,pady=100)
#Start Button 
play_btn = Button(frame,text="Play",font=("Arial",28))
play_btn.pack()

def next():
    frame.destroy()
    main.select_frame = Frame(main,bg="#1a0033") # frame for Selection section
    main.select_frame.pack()

    #PICK
    Label(main.select_frame,
          text="PICK",
          fg="#e6e6e6",
          font=("Arial",34),
          bg="#1a0033",
          padx=130,
          pady=100
        ).pack()

    player_choice_frame = Frame(main.select_frame,bg="#1a0033") # frame for player choice
    player_choice_frame.pack()

    
    main.player_choice = StringVar(value="X")

    for choice in ["O","X"]:
        Radiobutton(player_choice_frame,
                    text=choice,
                    value=choice,
                    variable=main.player_choice,
                    indicatoron=0,
                    font=("Arial",28,"bold"),
                    selectcolor="light green",
                    width=6,
                    pady=40,
                ).pack(side="left",padx=20)
    
    #SELECT DIFFICULTY    
    Label(
      main.select_frame,
      text="SELECT DIFFICULTY",
      fg="#e6e6e6",
      font=("Arial", 34),
      bg="#1a0033",
      pady=30,
    ).pack()

    diff_frame = Frame(main.select_frame, bg="#1a0033") #frame for difficulty
    diff_frame.pack()

    main.difficulty = StringVar(value="Easy")

    for level in ["Easy"]:
        Radiobutton(
            diff_frame,
            text=level,
            value=level,
            variable=main.difficulty,
            indicatoron=0,
            selectcolor="#90EE90",
            font=("Arial", 24),
            width=8,
            pady=30,
        ).pack(side="left", padx=20)

    #START
    Button(
      main.select_frame,
      text="START",
      font=("Arial", 26, "bold"),
      fg="#1a0033",
      width=10,
      pady=15,
      command=start_game,
    ).pack(pady=40)



#Game_Board
def start_game():
  main.select_frame.destroy() #remove main menu title and start btn 
  board_frame = Frame(main,bg="#1a0033") # new frame for creating 3x3 board
  board_frame.pack(expand=True)

  buttons.clear()
  for i in range(3):
    row = []                                                                                                                       
    for y in range(3):                                                                                                         
      btn = Button(board_frame,text="",font= ("Arial",36),width=8,height=3,command=lambda r=i, c=y: player_move(r, c),)                                                   
      btn.grid(row = i, column = y,pady=8,padx = 8)                                                                           
      row.append(btn)                                                                                                        
    buttons.append(row)                                                                                                 

  if main.player_choice.get() == "O":
        computer_move()


def player_move(r, c):
  if game_over:
    return
  if buttons[r][c]["text"] == "":
    buttons[r][c].config(text=main.player_choice.get())
    if not check_winner():
      computer_move()
  
def computer_move():
  if game_over:
    return
  computer_symbol = "O" if main.player_choice.get() == "X" else "X"

  empty_squares = [
      (r, c) for r in range(3) for c in range(3) if buttons[r][c]["text"] == ""
  ]

  if empty_squares:
    r, c = random.choice(empty_squares)
    buttons[r][c].config(text=computer_symbol)
    check_winner()


def check_winner():
  global game_over  

# 1. Check all 8 winning lines
  for line in WIN_LINES:
    (r1, c1), (r2, c2), (r3, c3) = line
    s1 = buttons[r1][c1]["text"]
    s2 = buttons[r2][c2]["text"]
    s3 = buttons[r3][c3]["text"]

    # If all 3 squares match and aren't empty, we have a winner
    if s1 != "" and s1 == s2 == s3:
      game_over = True
      # Highlight the winning squares in green
      for r, c in line:
        buttons[r][c].config(bg="light green")

      # Show who won
      winner_text = "You Win!" if s1 == main.player_choice.get() else "Computer Wins!"
      Label(main, text=winner_text, font=("Arial", 32, "bold"), fg="light green", bg="#1a0033").pack(pady=20)
      return True

  # 2. Check for a tie (no empty squares left)
  if all(buttons[r][c]["text"] != "" for r in range(3) for c in range(3)):
    game_over = True
    Label(main, text="It's a Tie!", font=("Arial", 32, "bold"), fg="#e6e6e6", bg="#1a0033").pack(pady=20)
    return True

  return False
 

play_btn.config(command=next)
main.mainloop()