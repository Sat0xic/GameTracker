"""
this program creates a csv file named tracker.csv that request a video game name from the user
and validates with IGDB an API which is owned by twitch to confirm the game exist, provides the genre of the game
and ask the status of the game IE are you Playing the game, have you Played the game or do you Want the game and
transcribes this into the csv file.
"""


import csv
import os
from tokens import get_access_token,search_game,return_genre


class GameTracker:
    def __init__(self,title,genre,status):
        self.title = title
        self.genre = genre
        self.status = status


    def __str__(self):
        match self.status:
            case "Played":
                return f"{self.title} - {self.genre}  - {self.status} ✅"
            case "Playing":
                return f"{self.title} - {self.genre} - {self.status} 🎮"
            case "Want":
                return f"{self.title} - {self.genre} - {self.status} 🎁"
        return None


def main():
    game_log = read_csv()  # if no csv file exist return empty list/loads csv file to be read
    new_games = []  # used for amending game log
    token = get_access_token()
    while True:
        while True:
            game_name = input("Enter game name: ")
            game_result = search_game(game_name,token)
            if game_result is None:
                print("API DOWN")
            elif game_result:
                break
            else:
                print("game not found")
        genre = return_genre(game_result,token)
        status = input("Enter your status: Played,Playing,Want ").capitalize()
        if status not in ["Played", "Playing", "Want"]:
            while True:
                status = input("Invalid input, please enter Played,Playing, or Want ").capitalize()
                if status in ["Played", "Playing", "Want"]:
                    break
        tracker = GameTracker(game_result[0]['name'], genre, status)
        print(tracker)
        if not is_duplicate(game_log, tracker):
            game_log.append(tracker)  # appends list to check for duplication
            new_games.append(tracker)  # appends list to add to csv
        else:
            print("Game already added")
        if add_game() == "Y":
            continue
        else:
            break
    amend_csv(new_games)


def add_game():
    while True:
        new_game = input("Add another game? Y/N ").upper()
        if new_game not in ["Y","N"]:
            print("Invalid input")
            continue
        elif new_game == "Y":
            return "Y"
        print("Goodbye")
        return "N"


def is_duplicate(game_log,tracker):
    for games in game_log:
        if games.title == tracker.title and games.genre == tracker.genre:
            return True
    return False


def read_csv():
    game_log = [] # empty list to store objects created
    try:
        with open("tracker.csv", 'r') as csvfile: # open a csv file name "tracker"
            reader = csv.DictReader(csvfile) #reader is an instance of class dictreader passed the tracker csvfile
            for row in reader: # loop through the csv file
                game_tracker = GameTracker(row["title"],row["genre"],row["status"]) #creates a GameTracker object from each row's title, genre, and status
                game_log.append(game_tracker)
            return game_log
    except FileNotFoundError:
        return game_log


def amend_csv(new_games):#requires a list to be passed to it
    file_exist = os.path.exists("tracker.csv") #os.path.exists returns bool if tracker exist
    with open("tracker.csv", 'a') as csvfile: #open csv file called tracker
        writer = csv.DictWriter(csvfile, fieldnames=["title", "genre", "status"]) #writer is instance of DictWriter
        if not file_exist:
            writer.writeheader()
        for row in new_games:
            writer.writerow({"title": row.title, "genre": row.genre, "status": row.status})


if __name__ == "__main__":
    main()