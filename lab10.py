import requests
import random

def get_random_post():
    random_id = random.randint(1, 100)

    api_url = f"https://jsonplaceholder.typicode.com/posts/{random_id}"
    
    try:
        response = requests.get(api_url)
        
        response.raise_for_status() 
        
        post_data = response.json()
        
        print(f"--- Отримано дані для ID: {random_id} ---")
        print(f"Номер айді (ID): {post_data['id']}")
        print(f"Титул (Title): {post_data['title']}")
        print(f"Тіло (Body): {post_data['body']}")
        print("-" * 35)

    except requests.RequestException as error:
        print(f"Сталася помилка при виконанні запиту: {error}")

if __name__ == "__main__":
    get_random_post()