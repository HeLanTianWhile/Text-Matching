# Text Matching 工具库

这是一个简单的文本匹配工具库，用于计算两个文本之间的相似度。

## 功能介绍

- 计算两个文本之间的相似度百分比
- 支持中文文本匹配

## 安装方法

### 方法1: 从PyPI安装（假设已发布）

```bash
pip install text_matching
```

### 方法2: 从源码安装

```bash
pip install -e .
```

## 使用示例

```python
from Text_Matching import text_matching

# 计算两个文本的相似度
score = text_matching("你好", "你好吗")
print(f"相似度: {score}%")
```

## 函数说明

### text_matching(text1, text2)

计算两个文本之间的相似度。

参数:
- text1: 第一个文本字符串
- text2: 第二个文本字符串

返回值:
- 两个文本的相似度百分比

## 许可证

MIT License