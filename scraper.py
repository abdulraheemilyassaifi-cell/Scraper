import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

def scrape():
    url = "https://techcrunch.com/category/venture/"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, 'html.parser')
    posts = soup.find_all('div', class_='post-block')
    
    with open('crm_leads.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        for post in posts:
            title = post.find('a', class_='post-block__title__link').text.strip()
            link = post.find('a', class_='post-block__title__link')['href']
            if any(x in title.lower() for x in ['crm', 'saas', 'sales']):
                writer.writerow([datetime.now().date(), title, link])

if __name__ == "__main__":
    scrape()
