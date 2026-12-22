import os
import requests
from dotenv import load_dotenv

load_dotenv()
BASE = "https://api.themoviedb.org/3"
api_key = os.getenv("TMDB_API_KEY")
#print(api_key) #debug

def getGenres():
    resp = requests.get(f"{BASE}/genre/movie/list",
                        timeout=15)
    resp.raise_for_status() #stops the script with an error if TMDb returns a failure code
    print(resp)
    # genres = resp.json()["genres"]
    # return {g["name"].lower(): g["id"] for g in genres}

#def suggestMovie(kind="movie", genre_id):
    

#def suggestSeries(kind="tv"):
    

print("""
      Do you want to watch:
      1. TV Series
      2. Movie
      """)
choice = int(input())

match choice:
    case 1:
        getGenres()
        print("""
              
              """)
        
    case 2:
        print()