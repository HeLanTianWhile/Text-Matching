# 测试安装后的包导入
# 方法1: 导入整个模块
import Text_Matching

# 测试功能
similarity1 = Text_Matching.text_matching('你好', '你好吗')
print(f'"你好" 和 "你好吗" 的相似度: {similarity1:.2f}%')

# 方法2: 直接导入函数
from Text_Matching import text_matching
similarity2 = text_matching('Python', 'Python编程')
print(f'"Python" 和 "Python编程" 的相似度: {similarity2:.2f}%')

# 测试text_matching_list函数
text_list = ['你好吗', '你好', '你好']
most_similar, similarity = Text_Matching.text_matching_list('你好', text_list)
print(f'"你好" 与列表中最相似的文本: "{most_similar}"，相似度: {similarity:.2f}%')

# 测试text_matching_matrix函数
matrix = Text_Matching.text_matching_matrix(text_list)
print("文本列表的相似度矩阵:")
for row in matrix:
    print([f"{sim:.2f}%" for sim in row])

# 测试Character_list_combination函数
combined_text = Text_Matching.Character_list_combination(["呀！！亭湖", "我是很感慨", "何蓝田各个国家和 "])
print(f"合并后的文本: {combined_text}")

print("\n成功! Text_Matching包已正确安装并可在任何路径下导入。")
input("按任意键继续...")
