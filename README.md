# pairwise-merge2048-order-undo

## 领域

游戏、图形与多媒体

## 主题

2048 合并次序与撤销重放

## 说明

单次合并标记、生成等动画提交、输入逐条排队。

初始状态下 `game/merge2048.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
