import requests

def test_api():

    url = "https://jsonplaceholder.typicode.com/posts/1"

    print("Testing API endpoint...")

    response = requests.get(url)

    print("Status Code:", response.status_code)
    print("Response Time:", response.elapsed)
    print("Response JSON:", response.json())

if __name__ == "__main__":
    test_api()