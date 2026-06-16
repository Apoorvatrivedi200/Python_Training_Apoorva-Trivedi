import requests
# url="https://jsonplaceholder.typicode.com/users"
# response=requests.get(url)
# data=response.json()
# # print(f"Name:{data['name']}")
# # print(f"Email:{data['email']}")
# # print(f"City:{data['address']['city']}")
# for user in data:
#     print(f"Name:{user['name']}-Email:{user['email']}")

#print first 5 posts
url="https://jsonplaceholder.typicode.com/posts"
response=requests.get(url)
data=response.json()
for posts in data[0:5]:
    print(f"PostID:{posts['id']}-Title:{posts['title']}")      