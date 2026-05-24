# Text Matching库的函数
def text_matching(text1, text2):
    # 计算文本1和文本2的相似度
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

    
