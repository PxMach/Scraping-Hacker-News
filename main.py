import requests
from bs4 import BeautifulSoup
import csv

url = "https://news.ycombinator.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Titre", "Prix"])
    ranks = soup.find_all("span", class_="rank")
    titles = soup.find_all("span", class_="titleline")
    scores = soup.find_all("span", class_="score")

    for rank, title, score in zip(ranks, titles, scores):
        writer.writerow([rank.text, title.text, score.text])
