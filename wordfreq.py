#返回数据中出现最多的前5字
def top5(text):
    d = {}
    for i in text:
        if i == " ":
            continue
        d[i] = d.get(i, 0) + 1
    return sorted(d.items(), key=lambda kv: kv[1], reverse=True)[:5]
#打开文件
def top5_file(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return top5(text)
#主流程             
def main():
    path = input("请输入文件名：")
    try:
        top = top5_file(path)
    except FileNotFoundError:
        print("文件不存在：", path)
        return
    print(top)
    with open("out.txt", "w", encoding="utf-8") as f:
        for ch, n in top:
            f.write(f"{ch} {n}\n")
    with open("out.txt", "r", encoding="utf-8") as f:
        print(f.read())
#流畅开始
if __name__ == "__main__":
    main()