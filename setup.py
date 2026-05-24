from setuptools import setup, find_packages

# 读取README文件内容（如果存在）
try:
    with open("README.md", "r", encoding="utf-8") as f:
        long_description = f.read()
except FileNotFoundError:
    long_description = "一个简单的文本匹配工具库，用于计算两个文本之间的相似度。"

setup(
    name="text_matching",
    version="0.1",
    description="一个简单的文本匹配工具库",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Your Name",
    author_email="your.email@example.com",  # 替换为实际邮箱
    url="https://github.com/yourusername/text_matching",  # 替换为实际仓库URL
    packages=["text_matching"],  # 包含text_matching包
    # py_modules已不再需要，因为使用了标准包结构
    include_package_data=True,
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Text Processing :: General",
    ],
    python_requires='>=3.6',
)