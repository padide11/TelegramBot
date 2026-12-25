import requests
import base_2

API_KEY = base_2.API

BASE_URL = "https://api.themoviedb.org/3"


def get_movie_info_by_id(movie_id):

    url = f"{BASE_URL}/movie/{movie_id}"
    my_params = {
        "api_key": API_KEY,
        "language": "en-US"
    }

    response = requests.get(url, params=my_params, timeout=15)
    print(response)

    if response.status_code != 200:
        return "ERROR"

    else:
        response = response.json()

        title = response.get("title")
        year = response.get("release_date", "")[:4]
        country_list = response.get("production_countries", [])
        country = ", ".join(item["name"] for item in country_list)
        imdb_rate = response.get("vote_average")
        genres = [item["name"] for item in response.get("genres", [])]

        return title, year, country, imdb_rate, genres


#def get_movie_info_by_name(movie_name, page=1):

    url = f"{BASE_URL}/search/movie"
    my_params = {
        "api_key": API_KEY,
        "query": movie_name,
        "page": page,
        "language": "en-US"
    }

    response = requests.get(url, params=my_params, timeout=15)

    if response.status_code != 200:
        return "ERROR"

    else:
        response = response.json()

        if len(response["results"]) == 0:
            return "NOT FOUND"

        movie_id = response["results"][0]["id"]

        # برای گرفتن ژانرها و کشور سازنده، جزئیات فیلم را هم می‌گیریم
        return get_movie_info_by_id(movie_id)


def get_movie_list(page=1):

    movie_data = []
    url = f"{BASE_URL}/movie/popular"

    my_params = {
        "api_key": API_KEY,
        "page": page,
        "language": "en-US"
    }

    response = requests.get(url, params=my_params, timeout=15)

    if response.status_code != 200:
        return "ERROR"

    else:
        response = response.json()

        for data in response["results"]:

            title = data.get("title")
            year = data.get("release_date", "")[:4]
            imdb_rate = data.get("vote_average")

            mydict = {
                "title": title,
                "year": year,
                "rate": imdb_rate
            }

            movie_data.append(mydict)

        return movie_data
    
def get_top_movies():

    movie_data = []

    url = f"{BASE_URL}/movie/top_rated"

    my_params = {
        "api_key": API_KEY,
        "language": "en-US"
    }

    response = requests.get(url, params=my_params)

    if response.status_code != 200:
        return "ERROR"

    else:
        response = response.json()

        for i in range(5):

            data = response["results"][i]

            title = data["title"]
            year = data["release_date"][:4]
            rate = data["vote_average"]

            mydict = {
                "title": title,
                "year": year,
                "rate": rate 
            }

            movie_data.append(mydict)

        return movie_data
def get_movie_info_by_name(movie_name, page=1):

    movie_data = []
    url = f"{BASE_URL}/search/movie"

    my_params = {
        "api_key": API_KEY,
        "query": movie_name,
        "page": page,
        "language": "en-US"
    }

    response = requests.get(url, params=my_params)

    if response.status_code != 200:
        return "ERROR"

    else:
        response = response.json()

        for data in response["results"][:5]:

            mydict = {
                "id": data["id"],
                "title": data["title"],
                "year": (data.get("release_date") or "")[:4]
            }

            movie_data.append(mydict)

        return movie_data


if __name__ == "__main__":

    # movie_id = input("enter movie id: ")
    # result = get_movie_info_by_id(movie_id)
    # print(f"result: {result}")

    # movie_name = input("enter movie name: ")
    # result = get_movie_info_by_name(movie_name)
    # print(f"result: {result}")

    page = input("enter page: ")
    result = get_movie_list(page)
    print(result)
