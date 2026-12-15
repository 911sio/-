
import json
import os
import urllib.request
import urllib.error
from datetime import datetime
from zoneinfo import ZoneInfo

# 日本時間
now = datetime.now(ZoneInfo("Asia/Tokyo"))
date_text = now.strftime("%Y年%m月%d日")

# 問題データを読み込む
with open("questions.json", "r", encoding="utf-8") as f:
    questions = json.load(f)

if not questions:
    raise ValueError("問題データがありません")

# 週ごとに問題を切り替える
week_number = now.isocalendar().week
question = questions[(week_number - 1) % len(questions)]

# GitHub投稿内容
title = f"【社会福祉士過去問】{date_text} 第{question['id']}問"

choices = "\n".join(
    f"- {choice}" for choice in question["choices"]
)

body = f"""# 社会福祉士国家試験 過去問

**配信日：** {date_text}

**分野：** {question['subject']}

**出典・年度：** {question['year']}

## 問題

{question['question']}

## 選択肢

{choices}

---

<details>
<summary>正解・解説を見る（クリック）</summary>

### 正解

**{question['answer']}**

### 解説

{question['explanation']}

</details>

---
自分の解答をコメントに残して復習しましょう！
"""

# GitHub APIでIssueを作成
token = os.environ["GITHUB_TOKEN"]
repository = os.environ["GITHUB_REPOSITORY"]

url = f"https://api.github.com/repos/{repository}/issues"

payload = json.dumps({
    "title": title,
    "body": body
}).encode("utf-8")

request = urllib.request.Request(
    url,
    data=payload,
    headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "X-GitHub-Api-Version": "2022-11-28"
    },
    method="POST"
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))
    print("投稿成功:", result["html_url"])

import json
import os
import urllib.request
import urllib.error
from datetime import datetime
from zoneinfo import ZoneInfo

# 日本時間
now = datetime.now(ZoneInfo("Asia/Tokyo"))
date_text = now.strftime("%Y年%m月%d日")

# 問題データを読み込む
with open("questions.json", "r", encoding="utf-8") as f:
    questions = json.load(f)

if not questions:
    raise ValueError("問題データがありません")

# 週ごとに問題を切り替える
week_number = now.isocalendar().week
question = questions[(week_number - 1) % len(questions)]

# GitHub投稿内容
title = f"【社会福祉士過去問】{date_text} 第{question['id']}問"

choices = "\n".join(
    f"- {choice}" for choice in question["choices"]
)

body = f"""# 社会福祉士国家試験 過去問

**配信日：** {date_text}

**分野：** {question['subject']}

**出典・年度：** {question['year']}

## 問題

{question['question']}

## 選択肢

{choices}

---

<details>
<summary>正解・解説を見る（クリック）</summary>

### 正解

**{question['answer']}**

### 解説

{question['explanation']}

</details>

---
自分の解答をコメントに残して復習しましょう！
"""

# GitHub APIでIssueを作成
token = os.environ["GITHUB_TOKEN"]
repository = os.environ["GITHUB_REPOSITORY"]

url = f"https://api.github.com/repos/{repository}/issues"

payload = json.dumps({
    "title": title,
    "body": body
}).encode("utf-8")

request = urllib.request.Request(
    url,
    data=payload,
    headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "X-GitHub-Api-Version": "2022-11-28"
    },
    method="POST"
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))
    print("投稿成功:", result["html_url"])
