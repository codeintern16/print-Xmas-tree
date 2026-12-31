# 🎄 Xmas Tree

朋友們一起用程式碼種聖誕樹，**任何程式語言都可以**。

## 怎麼交你的樹

### 方法一：用 Git

1. 按右上角的 **Fork**，把專案複製到自己的帳號。
2. 在 `tree-code` 下面新增一個自己的資料夾，放入程式碼和 `README.md`（格式如下）。
3. commit 並 push 到自己的 fork。
4. 回到這個專案，按 **Pull requests → New pull request → compare across forks**，選自己的 fork 後送出。
5. 等 repo 主人 merge，就完成了 🎉

``` 
tree-code
├── "你的暱稱"/   <-新增
│   ├── README.md
│   └── code-folder or file
├── ...
...
``` 

語言不限：Python、C、Rust、Go、Java、Shell、HTML、Scratch……都可以。

### 你的 README.md

+教收到你的程式的人怎麼把tree印出來
+作者
+語言和執行方式


## 最簡單的範例

以 Python 為例，存成 `tree.py`：

```python
height = 6

print(" " * (height - 1) + "★")
for i in range(height):
    print(" " * (height - 1 - i) + "*" * (2 * i + 1))
print(" " * (height - 1) + "|")
```

在你的資料夾裡執行，並把結果存成 `output.txt`：

```bash
python3 tree.py > output.txt
```

其他語言也一樣，把執行指令換掉就好。最後再加上你的 `README.md` 就完成了。

## Rule

- 只改自己的資料夾，不要動別人的樹。
- 不要用 `git push --force`，會蓋掉別人的作品。
- 不要上傳密碼、API key 或私人照片。
- 只交原始碼，不要上傳編譯後的執行檔或 `node_modules` 之類的套件資料夾。
- 執行別人的程式前，先看一下程式碼。

祝大家聖誕快樂 🎅
