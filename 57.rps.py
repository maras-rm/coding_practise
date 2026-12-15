# Challenge: Create a function to simulate a game of Rock, Paper, Scissors.

# Define a func that takes 2 strings
# inside the func implement the rules: r beats s, s beats p, p beats r
# return the result of the game either p1, p2 wins or a tie

# challenge can be found here: https://app.programiz.pro/community-challenges/preview/rock-paper-scissors/info

def rock_paper_scissors(player1_choice, player2_choice):

    # the rules via match casing 
    match (player1_choice, player2_choice):
        # If player one chose rock
        case 'rock', 'scissors':
            return 'player 1 wins.'
        case 'rock', 'paper':
            return 'player 2 wins.'
        
        # if player one chose scissors
        case 'scissors', 'rock':
            return 'player 2 wins.'
        case 'scissors', 'paper':
            return 'player 1 wins.'

        # if player one chose paper
        case 'paper', 'rock':
            return 'player 1 wins.'
        case 'paper', 'scissors':
            return 'player 2 wins.'
        
        # if both users chose the same choice
        case _:
            return 'It is a tie.'


if __name__ == "__main__":
    print(rock_paper_scissors("paper", "scissors")) # p2 wins
    print(rock_paper_scissors("rock", "scissors")) # p1 wins
    print(rock_paper_scissors("paper", "paper")) # draw

    

####################################
##        In the function         ##
## A different attempt of if/else ##

    # if (player1_choice == player2_choice) :
    #     return ('It is a tie.')

    # elif (player1_choice == r ):
    #     if (player2_choice == p):
    #         # p2 win
    #         return ('Player 2 wins')
    #     elif (player2_choice == s):
    #         # p1 win
    #         return ('Player 1 wins')

    # elif (player1_choice == s ):
    #     if (player2_choice == p):
    #         # p1 win
    #         return ('Player 1 wins')
    #     elif (player2_choice == r):
    #         # p2 win
    #         return ('Player 2 wins')

    # elif (player1_choice == p ):
    #     if (player2_choice == r):
    #         # p1 win
    #         return ('Player 1 wins')
    #     elif (player2_choice == s):
    #         # p2 win
    #         return ('Player 2 wins')