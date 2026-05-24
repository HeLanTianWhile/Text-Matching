# Text Matching库的函数
def text_matching(text1, text2):
    """
    计算文本1和文本2的相似度
    
    改进版算法，特别优化了短查询与长文档的匹配效果
    - 对于短查询，更注重查询词是否完全出现在文档中
    - 使用多因素综合评分，包括精确匹配和字符相似性
    """
    # 处理空字符串情况
    if not text1 or not text2:
        return 0.0
    
    # 计算查询字符串长度
    len_text1 = len(text1)
    len_text2 = len(text2)
    
    # 如果查询非常短（如技术术语），优先检查是否完全匹配
    exact_match_bonus = 0
    if len_text1 <= 10:  # 短查询阈值
        if text1 in text2:
            # 短查询完全匹配给予较高基础分数
            exact_match_bonus = 60  # 完全匹配基础分
            
            # 额外考虑查询在文档中的重要性（文档越短，匹配越重要）
            length_factor = min(40, 1000 / len_text2) if len_text2 > 0 else 0
            exact_match_bonus += length_factor
    
    # 基础字符匹配计算（双向）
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
    
    # 避免除以零错误
    if p1 == 0 or p2 == 0:
        return 0.0
    
    # 计算字符级相似度
    char_similarity1 = (p1 / len_text1) * 100  # 查询字符在文档中的匹配率
    char_similarity2 = (p2 / len_text2) * 100  # 文档字符在查询中的匹配率
    
    # 对于短查询，主要依靠精确匹配分数，字符相似度作为辅助
    # 对于长查询，综合考虑两种相似度
    if len_text1 <= 10:
        # 短查询：精确匹配分数为主，字符匹配为辅
        final_score = exact_match_bonus + (char_similarity1 * 0.3) + (char_similarity2 * 0.1)
    else:
        # 长查询：均衡考虑双向字符匹配
        final_score = (char_similarity1 * 0.6 + char_similarity2 * 0.4)
    
    # 确保分数在0-100之间
    return min(100, max(0, final_score))

def text_matching_list(text1, list):
    # 计算文本1与文本列表中的哪个最相似和其相似度
    p_list = []
    for i in list:
        p_list.append(text_matching(text1, i))
    # 找到相似度最高的文本
    max_p = max(p_list)
    max_index = p_list.index(max_p)
    # 返回
    return list[max_index], max_p

__all__ = ['text_matching', 'text_matching_list']