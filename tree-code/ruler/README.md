# ruler 的聖誕樹

- 作者：ruler
- 語言：x86-64 Assembly
- 環境：Linux x86-64（Windows 可用 WSL2）

## 怎麼執行

下載檔案後，在這個資料夾執行：

```bash
as -o tree.o tree.s && ld -o tree tree.o
./tree
```
