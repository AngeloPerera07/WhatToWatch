from PyMovieDb import IMDB

imdb = IMDB()

print("""
      Do you want to watch:
      1. TV Series
      2. Movie
      """)
choice = int(input())

match choice:
    case 1:
        res = imdb.popular_tv()
        print(res)
    case 2:
        print()