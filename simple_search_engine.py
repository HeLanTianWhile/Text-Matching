# 简单搜索引擎示例
# 基于text_matching库实现的轻量级搜索引擎，带有图形用户界面

from text_matching import text_matching, text_matching_list
import os
import tkinter as tk
from tkinter import ttk, scrolledtext

class SimpleSearchEngine:
    def __init__(self):
        """初始化搜索引擎"""
        self.documents = []  # 存储文档内容
        self.document_names = []  # 存储文档名称
        print("搜索引擎初始化成功！")
    
    def add_document(self, content, name=None):
        """
        添加文档到搜索引擎
        
        Args:
            content (str): 文档内容
            name (str, optional): 文档名称，如果不提供则自动生成
        """
        if name is None:
            name = f"文档_{len(self.documents) + 1}"
        
        self.documents.append(content)
        self.document_names.append(name)
        print(f"已添加文档: {name}")
    
    def add_documents_from_list(self, document_list, names_list=None):
        """
        批量添加文档
        
        Args:
            document_list (list): 文档内容列表
            names_list (list, optional): 文档名称列表
        """
        for i, content in enumerate(document_list):
            name = None if names_list is None else names_list[i]
            self.add_document(content, name)
    
    def search(self, query, top_k=1):
        """
        搜索最相关的文档
        
        Args:
            query (str): 搜索查询
            top_k (int): 返回前k个最相关的文档，默认为1（只返回相似度最高的）
            
        Returns:
            list: 包含(文档名称, 内容, 相似度)的列表
        """
        if not self.documents:
            print("搜索失败：没有可用文档")
            return []
        
        # 计算查询与所有文档的相似度
        similarities = []
        for i, doc in enumerate(self.documents):
            sim = text_matching(query, doc)
            similarities.append((self.document_names[i], doc, sim))
        
        # 按相似度降序排序
        similarities.sort(key=lambda x: x[2], reverse=True)
        
        # 返回前top_k个结果
        results = [(name, content, round(sim, 2)) for name, content, sim in similarities[:top_k]]
        return results
    
    def interactive_search(self):
        """交互式搜索界面（命令行）"""
        print("\n===== 交互式搜索引擎 =====")
        print("输入 'exit' 退出搜索")
        print(f"当前共有 {len(self.documents)} 个文档可供搜索")
        
        while True:
            query = input("\n请输入搜索关键词: ")
            if query.lower() == 'exit':
                print("搜索结束，感谢使用！")
                break
            
            results = self.search(query)
            
            if results:
                print(f"\n找到最相关的结果:")
                name, content, similarity = results[0]
                print(f"\n文档: {name}")
                print(f"相似度: {similarity}%")
                # 显示文档内容的前100个字符
                preview = content[:100] + "..." if len(content) > 100 else content
                print(f"内容预览: {preview}")
            else:
                print("未找到相关文档")
                
    def run_gui(self):
        """运行图形用户界面版本的搜索引擎"""
        # 创建主窗口
        root = tk.Tk()
        root.title("文本匹配搜索引擎")
        root.geometry("800x600")
        root.resizable(True, True)
        
        # 设置样式
        style = ttk.Style()
        style.configure("TLabel", font=('SimHei', 10))
        style.configure("TButton", font=('SimHei', 10))
        style.configure("TEntry", font=('SimHei', 10))
        
        # 创建顶部搜索区域
        search_frame = ttk.Frame(root, padding="10")
        search_frame.pack(fill=tk.X)
        
        ttk.Label(search_frame, text="搜索关键词:", font=('SimHei', 12)).pack(side=tk.LEFT, padx=5)
        
        search_entry = ttk.Entry(search_frame, width=50, font=('SimHei', 12))
        search_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        search_entry.focus()
        
        # 结果显示区域
        result_frame = ttk.LabelFrame(root, text="搜索结果", padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # 文档标题显示
        title_var = tk.StringVar()
        title_var.set("文档标题将显示在这里")
        ttk.Label(result_frame, textvariable=title_var, font=('SimHei', 14, 'bold'), foreground="#1a5276").pack(anchor=tk.W, pady=(0, 5))
        
        # 相似度显示
        similarity_var = tk.StringVar()
        similarity_var.set("相似度: 0%")
        ttk.Label(result_frame, textvariable=similarity_var, font=('SimHei', 10, 'italic')).pack(anchor=tk.W, pady=(0, 10))
        
        # 文档内容显示区域
        content_text = scrolledtext.ScrolledText(result_frame, wrap=tk.WORD, font=('SimHei', 12), bg="#faf9f7", padx=10, pady=10)
        content_text.pack(fill=tk.BOTH, expand=True)
        content_text.insert(tk.END, "请输入搜索关键词并点击搜索按钮开始查找文档...")
        content_text.config(state=tk.DISABLED)
        
        # 文档数量信息
        doc_count_var = tk.StringVar()
        doc_count_var.set(f"当前索引文档数量: {len(self.documents)}")
        ttk.Label(root, textvariable=doc_count_var, font=('SimHei', 9), foreground="#555").pack(side=tk.LEFT, padx=10, pady=5)
        
        # 搜索按钮功能
        def on_search():
            query = search_entry.get().strip()
            if not query:
                title_var.set("请输入搜索关键词")
                similarity_var.set("")
                content_text.config(state=tk.NORMAL)
                content_text.delete(1.0, tk.END)
                content_text.insert(tk.END, "请输入关键词后再搜索")
                content_text.config(state=tk.DISABLED)
                return
            
            # 执行搜索
            results = self.search(query)
            
            if results:
                name, content, similarity = results[0]
                title_var.set(name)
                similarity_var.set(f"相似度: {similarity}%")
                
                # 显示文档内容
                content_text.config(state=tk.NORMAL)
                content_text.delete(1.0, tk.END)
                content_text.insert(tk.END, content)
                content_text.config(state=tk.DISABLED)
            else:
                title_var.set("未找到相关文档")
                similarity_var.set("")
                content_text.config(state=tk.NORMAL)
                content_text.delete(1.0, tk.END)
                content_text.insert(tk.END, "没有找到与查询相关的文档。\n请尝试使用不同的关键词进行搜索。")
                content_text.config(state=tk.DISABLED)
        
        # 添加搜索按钮
        search_button = ttk.Button(search_frame, text="搜索", command=on_search)
        search_button.pack(side=tk.LEFT, padx=5)
        
        # 按Enter键触发搜索
        def on_enter(event):
            on_search()
        
        search_entry.bind("<Return>", on_enter)
        
        # 启动主循环
        root.mainloop()

# 示例使用代码
def main():
    # 创建搜索引擎实例
    engine = SimpleSearchEngine()
    
    # 预定义一些示例文档
    example_docs = [
        "Python是一种广泛使用的解释型、高级和通用的编程语言。Python支持多种编程范式，包括结构化、面向对象和函数式编程。Python语法简洁清晰，特色之一是强制用空白符作为语句缩进。Python具有丰富和强大的库，常被称为胶水语言，能够把用其他语言制作的各种模块（尤其是C/C++）很轻松地联结在一起。",
        "Java是一门面向对象编程语言，不仅吸收了C++语言的各种优点，还摒弃了C++里难以理解的多继承、指针等概念。Java语言作为静态面向对象编程语言的代表，极好地实现了面向对象理论，允许程序员以优雅的思维方式进行复杂的编程。Java具有简单性、面向对象、分布式、健壮性、安全性、平台独立与可移植性、多线程、动态性等特点。",
        "C++是一种计算机高级程序设计语言，由C语言扩展升级而产生，最早于1979年由本贾尼·斯特劳斯特卢普在贝尔实验室研发。C++既可以进行C语言的过程化程序设计，又可以进行以抽象数据类型为特点的基于对象的程序设计，还可以进行以继承和多态为特点的面向对象的程序设计。",
        "JavaScript是一种具有函数优先的轻量级，解释型或即时编译型的编程语言。虽然它是作为开发Web页面的脚本语言而出名，但是它也被用到了很多非浏览器环境中，JavaScript基于原型编程、多范式的动态脚本语言，并且支持面向对象、命令式和声明式（如函数式编程）风格。",
        "文本匹配是自然语言处理中的一个重要任务，用于计算两个文本之间的相似程度。文本匹配可以应用于信息检索、文本分类、问答系统等多个领域。常见的文本匹配算法包括TF-IDF、余弦相似度、编辑距离等。",
        "搜索引擎是一种用于从万维网等计算机网络中检索信息的软件系统。搜索引擎通常使用特定的计算机程序收集网络上的信息，然后对信息进行组织和处理，最后为用户提供查询服务。常见的搜索引擎包括百度、谷歌、必应等。"
    ]
    
    example_names = [
        "Python介绍",
        "Java介绍",
        "C++介绍",
        "JavaScript介绍",
        "文本匹配技术",
        "搜索引擎原理"
    ]
    
    # 添加示例文档
    engine.add_documents_from_list(example_docs, example_names)
    
    # 启动图形用户界面
    print("启动图形用户界面搜索引擎...")
    engine.run_gui()

if __name__ == "__main__":
    main()