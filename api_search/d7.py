import requests
def fetch_user(name):
    try:
        r = requests.get(f"https://api.github.com/users/{name}", timeout=10)
    except requests.exceptions.RequestException as e:
        print("网络错误", e)
        return None
    if r.status_code != 200:
        print(name, "抓取失败", r.status_code)
        return None
    return r.json()
def main():
    users = ["Gragon-X", "torvalds", "octocat", "no_such_user_xyz"]
    with open("user.csv", "w", encoding="utf-8") as f:
        f.write("login,public_repos,created_at,followers\n")
        for name in users:
            u = fetch_user(name)
            if u is None:
                continue
            f.write(f"{u['login']},{u['public_repos']},{u['created_at']},{u['followers']}\n")
if __name__ == "__main__":
    main()
    with open("user.csv", "r", encoding="utf-8") as r:
        print(r.read())