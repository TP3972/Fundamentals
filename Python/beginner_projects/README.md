Tic Tac Toe v1 Update:
Is now full screen .
Has background-color.
Game buttons are created using nested loop instead of one by one. 
When player clicks a square, that value is stored inside buttons array instead of being stored on the button itself.
Fixed computer_move function/method bug which causes recursion error by creating empty_squares array and using it.
check_winner method is less repetitive i.e, now uses win_lines array and for loop to check for win and if there are no winning lines and no empty squares left it says that it's a draw 
