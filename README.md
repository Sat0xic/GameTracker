# GameTracker

A command-line Python app that allows you to track your video game 
library by status. Games are validated against the IGDB database 
and saved to a local CSV file.

## Features
- Validates game names against the IGDB API before adding them
- Tracks games by status: Playing, Played, or Want
- Saves and loads your game library from a CSV file
- Detects and prevents duplicate entries
- Handles API downtime and invalid user input gracefully
- Built using object-oriented programming (OOP)

## Example Output
Enter game name: Halo
Enter your status: Played, Playing, Want: Played
Halo - Shooter - Played ✅
Add another game? Y/N: N
Goodbye

## Technologies Used
- Python
- [requests](https://pypi.org/project/requests/) library
- [IGDB API](https://api-docs.igdb.com/) via Twitch OAuth2
- CSV file I/O
- Object-Oriented Programming (OOP)

## How to Run
1. Register your app at [dev.twitch.tv](https://dev.twitch.tv) to 
   get your `client_id` and `client_secret`
2. Add your credentials to a `.env` file:
CLIENT_ID=your_client_id
CLIENT_SECRET=your_client_secret
3. Install dependencies:
pip install requests
4. Run the app:
python project_updated.py
> **Note:** This project requires `tokens.py` from the 
> twitch-igdb-app project to be in the same directory.

## What I Learned
- Designing and implementing a class with `__init__` and `__str__`
- Reading and writing CSV files using `csv.DictReader` and 
  `csv.DictWriter`
- Importing and reusing functions across multiple projects
- Implementing duplicate detection logic
- Handling edge cases like missing files and API downtime
