import requests

response = requests.get('http://127.0.0.1:8000/api/books/')
print(response.json())
#POST a New Book
book_data = {
    "title": "Django for Beginners",
    "author": "William S. Vincent",
    "published_date": "2022-01-01"
}

response = requests.post('http://127.0.0.1:8000/api/books/', json=book_data)
print(response.json())
# PUT (Update a Book)
updated_data = {
    "title": "Django for Pros",
    "author": "William S. Vincent",
    "published_date": "2023-01-01"
}

response = requests.put('http://127.0.0.1:8000/api/books/1/', json=updated_data)
print(response.json())
#DELETE a Book
response = requests.delete('http://127.0.0.1:8000/api/books/1/')
print(response.status_code)  # Should return 204
