import pandas as pd
import requests
from bs4 import BeautifulSoup
from pathlib import Path

url = "https://realpython.github.io/fake-jobs/"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

except requests.exceptions.RequestException as e:
    print(f"Error occurred: {e}")
    raise SystemExit(1)

html_content = response.content

soup = BeautifulSoup(html_content, "html.parser")

container = soup.find("div", id="ResultsContainer")

if container is None:
    print("Error in extracting the container")
    raise SystemExit(1)

cards = container.find_all("div", class_="card")

if not cards:
    print("Error in extracting the cards")
    raise SystemExit(1)

jobs = []

print("Extracting the data...")

for data in cards:

    title = data.find("h2", class_="title")

    if not title:
        print("Nothing extracted in the title")
        title = None
    else:
        title = title.get_text(strip=True)

    company = data.find("h3", class_="company")

    if not company:
        print("Nothing extracted in the company")
        company = None
    else:
        company = company.get_text(strip=True)

    location = data.find("p", class_="location")

    if not location:
        print("Nothing extracted in the location")
        location = None
    else:
        location = location.get_text(strip=True)

    job = {
        "title": title,
        "company": company,
        "location": location
    }

    jobs.append(job)

if not jobs:
    print("No jobs extracted")
    raise SystemExit(1)

jobs_save = pd.DataFrame(jobs)

print(jobs_save)

print("----------")

print("Dataset shape:")
print(jobs_save.shape)

print("Printing the first 5 jobs:")
print(jobs_save.head(5))

print("Missing values:")
print(jobs_save.isna().sum())

print("Duplicate records:")
print(jobs_save.duplicated().sum())

try:
    Path("data").mkdir(exist_ok=True)
    jobs_save.to_csv("data/jobs.csv", index=False)

except OSError as e:
    print(f"Error saving the file: {e}")
    raise SystemExit(1)

else:
    print("Data saved successfully")