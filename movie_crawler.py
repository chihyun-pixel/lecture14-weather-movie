import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

base_url = "https://ssr1.scrape.center/page/{}"

movies = []

for page in range(1, 11):
    print(f"正在爬取第 {page} 頁...")
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    items = soup.select(".el-card")

    for item in items:
        # 電影名稱
        title = item.select_one(".m-b-sm").text.strip()

        # 圖片 URL
        img_url = item.select_one("img")["src"]

        # 評分（有些可能沒有）
        score_tag = item.select_one(".score")
        score = score_tag.text.strip() if score_tag else ""

        # 類型（可能多個）
        categories = item.select(".categories span")
        category = ",".join([c.text for c in categories])

        movies.append({
            "title": title,
            "image_url": img_url,
            "score": score,
            "category": category
        })

    time.sleep(1)  # 禮貌性延遲

# 存成 CSV
df = pd.DataFrame(movies)
df.to_csv("movie.csv", index=False, encoding="utf-8-sig")

print("✅ movie.csv 已成功產生")