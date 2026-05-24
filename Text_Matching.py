# Text Matching库的函数
def text_matching(text1, text2):
    # 计算文本1和文本2的相似度，难度：1
    # 处理空字符串情况
    if not text1 or not text2:
        return 0.0
    # 以文本1为遍历目标，进行对比
    p1 = 0
    for i in text1:
        if i in text2:
            p1 += 1
    # 以文本2为遍历目标，进行对比
    p2 = 0
    for i in text2:
        if i in text1:
            p2 += 1
    l1 = len(text1) / p1
    l2 = len(text2) / p2
    # 计算相似度
    c1 = 100 / len(text1)
    c2 = 100 / len(text2)
    n1 = c1 * p1
    n2 = c2 * p2
    # 返回
    return (n1 + n2) / 2

def text_matching_list(text1, list):
    # 计算文本1与文本列表中的哪个最相似和其相似度，难度：2
    p_list = []
    for i in list:
        p_list.append(text_matching(text1, i))
    # 找到相似度最高的文本
    max_p = max(p_list)
    max_index = p_list.index(max_p)
    # 返回
    return list[max_index], max_p

def text_matching_matrix(text_list):
    # 计算文本列表中每个文本对的相似度矩阵，难度：3
    matrix = []
    for i in text_list:
        row = []
        for j in text_list:
            row.append(text_matching(i, j))
        matrix.append(row)
    # 返回
    return matrix

def Character_list_combination(text_list):
    # 将多个文本合成一个文本，难度：5
    # 导入random库
    import random
    # 处理空列表情况
    if not text_list:
        return ""
    # 初始化结果字符串
    result = ""
    str_list = []
    # 平均每个字符的数量
    text_len = 0
    for i in text_list:
        text_len += len(i)
    text_len = round(text_len / len(text_list))
    # 遍历文本列表，将每个文本的文字添加到列表中
    for i in text_list:
        for j in i:
            str_list.append(j)
    # 去掉重复的字符，直至列表长度与字符的数量平均
    for g in str_list:
        for h in str_list:
            if g == h:
                if len(str_list) == text_len:
                    break
                str_list.remove(h)
    # 打乱列表
    random.shuffle(str_list)
    # 从列表中取出字符，添加到结果字符串中
    for i in range(text_len):
        result += str_list[i]
    # 返回
    return result
