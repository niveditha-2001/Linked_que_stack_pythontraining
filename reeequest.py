import requests
url="https://online.wscubetech.com/"
r=requests.get(url)
print(r.status_code)  # 200 = success
# print(r.text)           # raw HTML or JSON

# data = {'name': 'Alice', 'email': 'alice@example.com'}
# response = requests.post('https://httpbin.org/post', data=data)
# print(response.json())