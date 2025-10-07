import requests
import json

url = "https://shop.garena.my/api/auth/player_id_login"

payload = {
  "app_id": 100067,
  "login_id": "12345678"
}

headers = {
  'User-Agent': "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36",
  'Accept': "application/json, text/plain, */*",
  'Accept-Encoding': "gzip, deflate, br, zstd",
  'Content-Type': "application/json",
  'Referer': "https://shop.garena.my/?app=100067",
  'Accept-Language': "en-GB,en;q=0.9,km;q=0.8,en-US;q=0.7,id;q=0.6",
  'Cookie': "_fbp=fb.1.1756116322127.398500750132210020; region=MY; mspid2=95689f0d9e62f723cfe8125633068368; _ga=GA1.1.1191031954.1756116392; language=en; source=mb; datadome=R6CfekPJyMnaWnC~VSgxbw8OY5_fMMriMX28vX1CGIPZnXaLHn2Jzz0rYA6wwQvs4NTF4IK2DM7IK6h~iZqa9Ws2VU67kPGobc3P5mMKwnvlGmD6EVHIfOTbpCwBg3Xc; session_key=0tj8bwegko3a6gjyv70zki6q1gru7n8q; _ga_9F1KGGRJHY=GS2.1.s1759877403$o22$g0$t1759877422$j41$l0$h0"
}

response = requests.post(url, data=json.dumps(payload), headers=headers)

print(response.text)