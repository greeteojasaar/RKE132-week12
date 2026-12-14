import sqlite3

def get_all_games():

    with sqlite3.connect("TopGamesDB.db") as connection:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id, name, releaseYear
            FROM Game
            ORDER BY id;
            """)

        return cursor.fetchall()


def get_games_with_genres():

    with sqlite3.connect("TopGamesDB.db") as connection:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Game.name, Genre.name
            FROM Game
            JOIN GenreInGame ON Game.id = GenreInGame.gameId
            JOIN Genre ON Genre.id = GenreInGame.genreId
            ORDER BY Game.name, Genre.name;
            """)

        return cursor.fetchall()


def search_games(keyword):

    with sqlite3.connect("TopGamesDB.db") as connection:
            cursor = connection.cursor()

            cursor.execute("""
                select id, name, releaseYear
                from Game
                where lower(name) like ?
                order by name;
                """, (f"%{keyword.lower()}%",))

    return cursor.fetchall()


games = search_games("zel")

for game in games:
    print(game)