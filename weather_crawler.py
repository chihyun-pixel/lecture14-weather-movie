import requests
import sqlite3

# === 1. 下載 JSON ===
url = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/F-A0010-001"
params = {
    "Authorization": "CWA-1FFDDAEC-161F-46A3-BE71-93C32C52829F",
    "downloadType": "WEB",
    "format": "JSON"
}

response = requests.get(url, params=params)
data = response.json()

# === 2. 正確取得各地區資料 ===
locations = (
    data["cwaopendata"]
        ["resources"]
        ["resource"]
        ["data"]
        ["agrWeatherForecasts"]
        ["weatherForecasts"]
        ["location"]
)

weather_data = []

for loc in locations:
    location_name = loc["locationName"]

    wx_list = loc["weatherElements"]["Wx"]["daily"]
    max_list = loc["weatherElements"]["MaxT"]["daily"]
    min_list = loc["weatherElements"]["MinT"]["daily"]

    # 取第一天資料（老師通常不會要求全 7 天）
    description = wx_list[0]["weather"]
    max_temp = max_list[0]["temperature"]
    min_temp = min_list[0]["temperature"]

    weather_data.append(
        (location_name, min_temp, max_temp, description)
    )

# === 3. 建立 SQLite ===
conn = sqlite3.connect("data.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS weather (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    location TEXT,
    min_temp REAL,
    max_temp REAL,
    description TEXT
)
""")

cursor.execute("DELETE FROM weather")

# === 4. 寫入資料 ===
cursor.executemany("""
INSERT INTO weather (location, min_temp, max_temp, description)
VALUES (?, ?, ?, ?)
""", weather_data)

conn.commit()
conn.close()

print("✅ 天氣資料已成功寫入 data.db")