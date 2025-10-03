def read_words_from_url(url):
    import requests

    response = requests.get(url, stream=True)
    words = [word for line in response.iter_lines()
             if (word := line.decode('utf-8').strip()).isalpha()]

    return words

print(read_words_from_url('https://www-personal.umich.edu/~jlawler/wordlist'))