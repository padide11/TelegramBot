import requests

def get_movie_info_by_id(movie_id):

    url = f'https://moviesapi.ir/api/v1/movies/{movie_id}'
    response = requests.get(url)
    print(response)
    if response.status_code != 200:
        return "ERROR"
    
    else:
        response = response.json()
        title = response['title']
        year = response['year']
        country = response['country']
        director = response['director']
        imdb_rate = response['imdb_rating']

        return title , year, country, director, imdb_rate

def get_movie_info_by_name(movie_name, page=1):
    url = f'https://moviesapi.ir/api/v1/movies'
    my_params = {
        'q': movie_name ,
        'page':page
    }

    response = requests.get(url, params=my_params)

    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        response = response['data'][0]

        title = response['title']
        year = response['year']
        country = response['country']
        imdb_rate = response['imdb_rating']
        genres = response['genres']

        return title, year, country, imdb_rate, genres


def get_movie_list(page=1):
    movie_data = []
    url = 'https://moviesapi.ir/api/v1/movies'
    
    my_params = {
        'page':page
    }
    response = requests.get(url , params=my_params)

    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        
        for i in range(10):

            data = response['data'][i]
            title = data['title']
            year = data['year']
            country = data['country']
            imdb_rate = data['imdb_rating']
            mydict = {'title':title, 'year':year , 'country':country , 'rate':imdb_rate }
            movie_data.append(mydict)
            # print(f"title: {title} / year: {year} / country : {country} / rate: {imdb_rate}")
            # print('-'*30)

        return movie_data
    
if __name__ == '__main__':
    # movie_id = input('enter movie id: ')
    # result = get_movie_info_by_id(movie_id)
    # print(f'result: {result}')
    # movie_name = input('enter movie name: ')
    # result = get_movie_info_by_name(movie_name)
    # print(f'result: {result}')
    page = input('enter page: ')
    get_movie_list(page)