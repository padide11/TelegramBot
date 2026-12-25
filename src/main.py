import sqlite3
from fastapi_offline import FastAPIOffline

app = FastAPIOffline()

# اتصال به دیتابیس
connection = sqlite3.connect("movies.db", check_same_thread=False)
cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    score REAL,
    year INTEGER,
    country TEXT,
    image TEXT
)
""")

connection.commit()



@app.post("/movies/")
def add_movie(name: str, score: float, year: int,
              country: str, image: str):

    cursor.execute("""
    INSERT INTO movies (name, score, year, country, image)
    VALUES (?, ?, ?, ?, ?)
    """, (name, score, year, country, image))

    connection.commit()

    return {"message": "Movie added successfully"}


@app.get("/movies/")
def get_movies():

    cursor.execute("SELECT * FROM movies")
    movies = cursor.fetchall()

    return movies



@app.get("/movies/{movie_id}")
def get_movie(movie_id: int):

    cursor.execute(
        "SELECT * FROM movies WHERE id = ?",
        (movie_id,)
    )

    movie = cursor.fetchone()

    return movie



@app.get("/search/")
def search_movie(name: str):

    cursor.execute(
        "SELECT * FROM movies WHERE name LIKE ?",
        (f"%{name}%",)
    )

    movies = cursor.fetchall()

    return movies


@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, name: str, score: float,
                 year: int, country: str, image: str):

    cursor.execute("""
    UPDATE movies
    SET name = ?, score = ?, year = ?, country = ?, image = ?
    WHERE id = ?
    """, (name, score, year, country, image, movie_id))

    connection.commit()

    return {"message": "Movie updated successfully"}



@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):

    cursor.execute(
        "DELETE FROM movies WHERE id = ?",
        (movie_id,)
    )

    connection.commit()

    return {"message": "Movie deleted successfully"}