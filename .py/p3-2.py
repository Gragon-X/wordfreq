def top5(text):
    d = {}
    for i in text:
        if i == " ":
            continue
        d[i] = d.get(i, 0) + 1
    return sorted(d.items(), key=lambda kv: kv[1], reverse=True)[:5]
print(top5("banana"))
print(top5("a b a b c"))
print(top5("苏 晚 苏 晚 苏"))