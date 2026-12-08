import pandas as pd
from errorhandlling import errorhandle

import requests
from bs4 import BeautifulSoup

url = "https://realpython.github.io/fake-jobs/"

try:
    response = requests.get(url, timeout=10)
except response.Exceptions.HTTPError as e:
    print(f"error occured:(e)")
else:
    response.raise_for_status()

html_content = response.content

soup = BeautifulSoup(html_content, "html.parser")

result = soup.find_all("h2", class_="title")

container = soup.find("div",id="ResultsContainer")
cards = container.find_all("div",class_="card")
jobs=[]
print("extracting the data...")

for data in cards:
    
    errorhandle(title)
    title = data.find("h2",class_="title").get_text(strip=True)
    errorhandle(company)
    company = data.find("h3",class_="company").get_text(strip=True)
    errorhandle(location)
    location = data.find("p",class_="location").get_text(strip=True)
    title_save = pd.read_csv(title)
    company_save = pd.read_csv(company)
    location_save = pd.read_csv(location)
    
    
    print(title_save)
    print(company_save)
    print(location_save) 
    print("----------")
    
    print(title_save.shape)
    print(company_save.shape)
    print(location_save.shape)
    
    print("printing the first 5 jobs")
    
    print(title_save[:,5])
    print(company_save_save[:,5])
    print(location_save[:,5])
    
    title_save.to_csv("data/jobs")
    company_save.to_csv("data/jobs")
    location_save.to_csv("data/jobs")