# this code is for experiment purpose to check that we convert imdb id to tmdb id.

import requests
# we have both tmdb and imdb(Hollywood) ids in our dataset, we will use tmdb id to fetch the posters and other details of the movies. So we need to convert imdb id to tmdb id first
API_KEY = "adc7fa7dc3a07f2cab400daa5faa4092"

def get_tmdb_id(imdb_id):

    url = f"https://api.themoviedb.org/3/find/{imdb_id}?api_key={API_KEY}&external_source=imdb_id"

    response = requests.get(url)
    data = response.json()

    # check if movie found
    if len(data['movie_results']) == 0:
        return None

    return data['movie_results'][0]['id']
ans=get_tmdb_id("tt15354916")
print(ans)


def get_movie_name(tmdb_id):

    url = f"https://api.themoviedb.org/3/movie/{tmdb_id}?api_key={API_KEY}"

    response = requests.get(url)
    data = response.json()

    # check if valid response
    if 'title' not in data:
        return None

    return data['title']


ans2=get_movie_name(ans)
print(ans2)

# aa rite apde tmdb id ne imdb id ma convert kri sakiye and fetch kri sakiye