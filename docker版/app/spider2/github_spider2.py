
"""
GitHub 仓库爬虫：抓仓库 -> 把英文介绍翻成中文 -> 写 github2.csv
"""

import csv                      # 读写 CSV 文件（Excel 能打开的那种表格）
import logging                   # 打日志：屏幕上显示程序跑到哪了
import os                        # 读环境变量，用来拿密钥
from datetime import datetime    # 拿当前时间

import requests                  # 发网络请求，去 GitHub 要数据
from dotenv import load_dotenv   # 从 2.env 文件里读密钥
import translators as ts         # 翻译包：把英文翻成中文

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(filename)s %(funcName)s %(lineno)s %(message)s')

load_dotenv("2.env")
token = os.getenv("GITHUB_TOKEN")
github_url = "https://api.github.com/search/repositories"


FIELDS = ["项目名字", "项目介绍", "项目星数", "项目链接", "作者主页", "项目介绍中文"]
all_repos = []
all_githubs = []

# 用作翻译
def fanyi(text):

    if not text:
        return ""
    try:
        return ts.translate_text(text, translator="alibaba",
                                 from_language="en", to_language="zh")
    except Exception:
        return text

#爬取数据并用.json转化response对象
def github():

    for num in range(1, 6):
        headers = {"Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}"}
        params = {"q": "stars:>0",
                  "order": "desc",
                  "page": num,
                  "per_page": 100}
        res = requests.get(github_url, headers=headers, params=params)
        if res.status_code == 200:
            logging.info("请求成功将json转化为字典格式")
            data = res.json()
            all_repos.extend(data["items"])
        else:
            logging.error(f"请求出错了{res.status_code}")
    github2()

# 筛选自己想要的数据，转化字典的key
def github2():

    for i in range(1, len(all_repos)):
        desc = all_repos[i]["description"]
        one_github = {"项目名字": all_repos[i]["name"],
                      "项目介绍": desc,
                      "项目星数": all_repos[i]["stargazers_count"],
                      "项目链接": all_repos[i]["html_url"],
                      "作者主页": all_repos[i]["owner"]["html_url"],
                      "项目介绍中文": fanyi(desc)}
        all_githubs.append(one_github)


# 写入csv文件
def github_csv():

    with open("github2.csv", "w", encoding="utf-8", newline="") as f:

        writer = csv.DictWriter(f, fieldnames=["项目名字", "项目介绍", "项目星数", "项目链接", "作者主页","项目介绍中文"])
        writer.writeheader()
        writer.writerows(all_githubs)
        writer.writerow({"项目名字": f"# 生成时间：{datetime.now():%Y-%m-%d %H:%M:%S}"})
github()
github_csv()



