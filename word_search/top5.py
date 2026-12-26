def top5(text):
    d = {}
    for i in text:
        if i == " ":
            continue
        d[i] = d.get(i, 0) + 1
    return sorted(d.items(), key=lambda kv: kv[1], reverse=True)[:5]
    
def top5_file(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return top5(text)

with open("out.txt", "w", encoding="utf-8") as f:
    for ch, n in top5_file("sample.txt"):
        f.write(f"{ch} {n}\n")