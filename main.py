import requests
from bs4 import BeautifulSoup

url = "https://realpython.github.io/fake-jobs/"

response = requests.get(url, timeout=10)
response.raise_for_status()

html_content = response.content

soup = BeautifulSoup(html_content, "html.parser")

result = soup.find_all("h2", class_="title")

container = soup.find("div",id="ResultsContainer")
cards = container.find_all("div",class_="card")
jobs=[]

for data in cards:
    
    title = data.find("h2",class_="title").get_text(strip=True)
    company = data.find("h3",class_="company").get_text(strip=True)
    location = data.find("p",class_="location").get_text(strip=True)
    print(title)
    print(company)
    print(location) 
    print("----------")