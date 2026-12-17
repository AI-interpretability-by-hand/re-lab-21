# 21 · Testing on unfamiliar prompts

**换一套提示模板**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#21) · Python 3.12 · Standard library · 标准库

同一个干预，在熟悉问法下平均提高 0.5 个 logit 单位，换一种问法只提高 0.1。四份档案能给这 0.4 的落差多大分量？

An intervention adds 0.5 logit units under familiar wording and just 0.1 under a new template. How much weight should four records carry in our estimate of that gap?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO boot`。有放回地抽取四个配对差，枚举所有有序样本，按均值从小到大排序。 将 `todo("boot")` 替换为你的表达式。

Find `# TODO boot` in `lab.py`. Enumerate every ordered resample with replacement of the four paired differences. Sort their means. Replace `todo("boot")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

删去第三份档案后重新计算区间。

Recompute the interval after omitting the third record.

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
