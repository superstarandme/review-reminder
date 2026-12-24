# review-reminder：间隔复习提醒

我的第一个小项目。一个命令行小工具，记录学过的主题，按**第 2 天、第 7 天、第 30 天**提醒我自测复习。

## 为什么做这个

我的第一篇研究笔记《如何有效地学习：自测与间隔复习》查证后发现，证据最强的两个学习方法是**自测**和**间隔复习**，重读和划重点效果有限。这个工具就是把结论落到日常：学完一个主题记下来，到期先自测、再看笔记对答案。

研究笔记：https://github.com/superstarandme/learning-notes/blob/main/research/how-to-learn-effectively.md

## 用法

只需要 Python 3，不用装任何库。

```bash
# 记录一个刚学完的主题
python review_reminder.py add "ROS 2 节点与话题"

# 查看全部记录和待复习日期
python review_reminder.py list

# 查看今天到期的复习
python review_reminder.py due

# 完成一次复习后标记（数字是 list 里的编号）
python review_reminder.py done 1
```

记录保存在同目录的 `reviews.json` 里。

## 接下来想加的

- [ ] 复习间隔可以根据自测结果自动调整（答得好拉长，答得差缩短）
- [ ] 每篇学习笔记结尾的 3 个自测问题可以直接导入
- [ ] 简单的统计：本周复习了多少次、坚持了多少天

慢慢来，一步步充实。
