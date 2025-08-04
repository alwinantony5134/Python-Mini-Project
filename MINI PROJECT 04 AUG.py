# # 1. TIC TAC TOE

# import random

# def print_board(board):
#     print("\n")
#     print(f" {board[0]} | {board[1]} | {board[2]}")
#     print("---|---|---")
#     print(f" {board[3]} | {board[4]} | {board[5]}")
#     print("---|---|---")
#     print(f" {board[6]} | {board[7]} | {board[8]}")
#     print("\n")

# def check_win(board, player):
#     win_combos = [
#         [0,1,2], [3,4,5], [6,7,8],  
#         [0,3,6], [1,4,7], [2,5,8],  
#         [0,4,8], [2,4,6]            
#     ]
#     return any(all(board[i] == player for i in combo) for combo in win_combos)

# def get_available_moves(board):
#     return [i for i in range(9) if board[i] not in ['X', 'O']]

# def player_move(board, player):
#     while True:
#         try:
#             move = int(input(f"Player {player}, enter position (1-9): ")) - 1
#             if move in get_available_moves(board):
#                 board[move] = player
#                 break
#             else:
#                 print(" Invalid move. Try again.")
#         except ValueError:
#             print(" Please enter a valid number.")

# def computer_move(board):
#     move = random.choice(get_available_moves(board))
#     board[move] = 'O'
#     print(f" Computer chose position {move + 1}")

# def is_draw(board):
#     return all(spot in ['X', 'O'] for spot in board)

# def main():
#     print("Welcome to Tic Tac Toe (Player vs Computer)")
#     board = ['1','2','3','4','5','6','7','8','9']
#     print_board(board)

#     while True:
#         # Player X move
#         player_move(board, 'X')
#         print_board(board)
#         if check_win(board, 'X'):
#             print("You win!")
#             break
#         if is_draw(board):
#             print("It's a draw!")
#             break

#         # Computer move
#         computer_move(board)
#         print_board(board)
#         if check_win(board, 'O'):
#             print("You lose! Computer wins.")
#             break
#         if is_draw(board):
#             print(" It's a draw!")
#             break

# if __name__ == "__main__":
#     main()

# # 2. ODD / EVEN CRICKET

# import random

# # Function to get validated player
# def get_player_choice():
#     while True:
#         try:
#             choice = int(input("Enter your choice (1 to 6): "))
#             if 1 <= choice <= 6:
#                 return choice
#             else:
#                 print("Invalid input. Please enter a number between 1 and 6.")
#         except ValueError:
#             print("Invalid input. Please enter an integer.")

# def play_odd_even():
#     while True:
#         toss_choice = input("Choose 'odd' or 'even' for the toss: ").lower()
#         if toss_choice in ('odd', 'even'):
#             break
#         else:
#             print("Invalid choice. Please enter 'odd' or 'even'.")

#     player_num = get_player_choice()
#     computer_num = random.randint(1, 6)

#     total_sum = player_num + computer_num

#     print(f"You chose: {player_num}")
#     print(f"Computer chose: {computer_num}")
#     print(f"Total sum: {total_sum}")

#     # Determine if odd or even
#     if total_sum % 2 == 0:
#         result = "even"
#         print("The sum is even.")
#     else:
#         result = "odd"
#         print("The sum is odd.")

#     # Determine winner of toss
#     if result == toss_choice:
#         print("You win the toss!")
#         return "player"
#     else:
#         print("Computer wins the toss!")
#         return "computer"

# def batting_innings(player_name):
#     score = 0
#     print(f"\n{player_name} is batting.")
#     while True:
#         try:
#             player_throw = int(input(f"{player_name}, enter your batting number (1-6): "))
#             if not (1 <= player_throw <= 6):
#                 print("Invalid input. Please enter a number between 1 and 6.")
#                 continue
#         except ValueError:
#             print("Invalid input. Please enter an integer.")
#             continue

#         computer_throw = random.randint(1, 6)

#         print(f"{player_name} threw: {player_throw}")
#         print(f"Computer threw: {computer_throw}")

#         if player_throw == computer_throw:
#             print(f"{player_name} is OUT!")
#             break
#         else:
#             score += player_throw
#             print(f"Current score for {player_name}: {score}")
#     return score

# while True:
#     toss_winner = play_odd_even()
#     player_score = 0
#     computer_score = 0

#     if toss_winner == "player":
#         player_score = batting_innings("Player")
#         print(f"Player's final score: {player_score}")
#         computer_score = batting_innings("Computer")
#         print(f"Computer's final score: {computer_score}")
#     else:
#         computer_score = batting_innings("Computer")
#         print(f"Computer's final score: {computer_score}")
#         player_score = batting_innings("Player")
#         print(f"Player's final score: {player_score}")

#     if player_score > computer_score:
#         print("\nPlayer wins the match!")
#     elif computer_score > player_score:
#         print("\nComputer wins the match!")
#     else:
#         print("\nIt's a draw!")

#     play_again = input("Do you want to play again? (yes/no): ").lower()
#     if play_again != "yes":
#         break

# print("Thanks for playing Hand Cricket!")

# # 3.LIBRARY MANAGEMENT AND OOPS

# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
#         self.is_borrowed = False

#     def __str__(self):
#         status = "Available" if not self.is_borrowed else "Borrowed"
#         return f"'{self.title}' by {self.author} - {status}"


# class Library:
#     def __init__(self, name):
#         self.name = name
#         self.books = []

#     def add_book(self, title, author):
#         new_book = Book(title, author)
#         self.books.append(new_book)
#         print(f"Added book: {title} by {author}")

#     def display_books(self):
#         print(f"\nBooks in {self.name}:")
#         for book in self.books:
#             print(book)

#     def borrow_book(self, title):
#         for book in self.books:
#             if book.title.lower() == title.lower() and not book.is_borrowed:
#                 book.is_borrowed = True
#                 print(f"You have borrowed '{book.title}'")
#                 return
#         print("Sorry, this book is not available or already borrowed.")

#     def return_book(self, title):
#         for book in self.books:
#             if book.title.lower() == title.lower() and book.is_borrowed:
#                 book.is_borrowed = False
#                 print(f"You have returned '{book.title}'")
#                 return
#         print("Book not found or wasn't borrowed.")


# if __name__ == "__main__":
#     lib = Library("local library")

#     lib.add_book("The Psychology of Money", "Morgan Housel")
#     lib.add_book("The Alchemist", "Paulo Coelho")
#     lib.add_book("It Ends with Us", "Colleen Hoover.")
#     lib.add_book("Ikigai", "Francesc Miralles and Hector Garcia")

#     lib.display_books()

#     lib.borrow_book("2024")
#     lib.display_books()

#     lib.return_book("2025")
#     lib.display_books()

# # LETCODE EASY AND MEDIUM

# # 4.EASY

# def twoSum(nums, target):
#     seen = {}
#     for i, num in enumerate(nums):
#         diff = target - num
#         if diff in seen:
#             return [seen[diff], i]
#         seen[num] = i

# nums = [2, 7, 8, 12]
# target = 9
# result = twoSum(nums, target)
# print("Output:", result)

# # 5. MEDIUM

# def length_of_longest_substring(s: str) -> int:
#     char_set = set()
#     left = 0
#     max_length = 0

#     for right in range(len(s)):
#         while s[right] in char_set:
#             char_set.remove(s[left])
#             left += 3
#         char_set.add(s[right])
#         max_length = max(max_length, right - left + 2)

#     return max_length

# input_str = "ALWIN"
# result = length_of_longest_substring(input_str)
# print("Input:", input_str)
# print("Output:", result)
