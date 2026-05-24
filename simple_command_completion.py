#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
简易命令补全工具（带图形界面）

这个工具不需要依赖readline/pyreadline库，直接使用tkinter创建图形界面，
并利用text_matching库进行命令匹配和推荐。
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json

# 导入我们的文本匹配库
from text_matching import text_matching

# 预定义的关键命令列表
KEY_COMMANDS = [
    'search',     # 搜索命令
    'add_doc',    # 添加文档
    'list_docs',  # 列出所有文档
    'help',       # 显示帮助
    'quit',       # 退出程序
    'exit',       # 退出程序
    'create',     # 创建新文档
    'delete',     # 删除文档
    'update',     # 更新文档
    'save',       # 保存文档
    'load',       # 加载文档
    'find',       # 查找文档
    'sort',       # 排序文档
    'filter',     # 过滤文档
    'import',     # 导入文档
    'export',     # 导出文档
    'copy',       # 复制文档
    'paste',      # 粘贴内容
    'cut',        # 剪切内容
    'undo',       # 撤销操作
    'redo',       # 重做操作
    'clear',      # 清除内容
    'reset',      # 重置设置
    'settings',   # 打开设置
    'about'       # 关于信息
]

# 示例文档名称
DOCUMENT_NAMES = [
    "Python介绍",
    "Java介绍",
    "C++介绍",
    "JavaScript介绍",
    "文本匹配技术",
    "搜索引擎原理"
]

# 文档内容（用于智能搜索）
DOCUMENT_CONTENTS = {
    "Python介绍": "Python是一种广泛使用的解释型、高级和通用的编程语言。Python支持多种编程范式，包括结构化、面向对象和函数式编程。Python语法简洁清晰，特色之一是强制用空白符作为语句缩进。Python具有丰富和强大的库，常被称为胶水语言，能够把用其他语言制作的各种模块（尤其是C/C++）很轻松地联结在一起。",
    "Java介绍": "Java是一门面向对象编程语言，不仅吸收了C++语言的各种优点，还摒弃了C++里难以理解的多继承、指针等概念。Java语言作为静态面向对象编程语言的代表，极好地实现了面向对象理论，允许程序员以优雅的思维方式进行复杂的编程。Java具有简单性、面向对象、分布式、健壮性、安全性、平台独立与可移植性、多线程、动态性等特点。",
    "C++介绍": "C++是一种计算机高级程序设计语言，由C语言扩展升级而产生，最早于1979年由本贾尼·斯特劳斯特卢普在贝尔实验室研发。C++既可以进行C语言的过程化程序设计，又可以进行以抽象数据类型为特点的基于对象的程序设计，还可以进行以继承和多态为特点的面向对象的程序设计。",
    "JavaScript介绍": "JavaScript是一种具有函数优先的轻量级，解释型或即时编译型的编程语言。虽然它是作为开发Web页面的脚本语言而出名，但是它也被用到了很多非浏览器环境中，JavaScript基于原型编程、多范式的动态脚本语言，并且支持面向对象、命令式和声明式（如函数式编程）风格。",
    "文本匹配技术": "文本匹配是自然语言处理中的一个重要任务，用于计算两个文本之间的相似程度。文本匹配可以应用于信息检索、文本分类、问答系统等多个领域。常见的文本匹配算法包括TF-IDF、余弦相似度、编辑距离等。",
    "搜索引擎原理": "搜索引擎是一种用于从万维网等计算机网络中检索信息的软件系统。搜索引擎通常使用特定的计算机程序收集网络上的信息，然后对信息进行组织和处理，最后为用户提供查询服务。常见的搜索引擎包括百度、谷歌、必应等。"
}

# 所有可能的补全选项
ALL_COMPLETIONS = KEY_COMMANDS + DOCUMENT_NAMES

class CommandCompletionApp:
    """命令补全应用程序类"""
    
    def __init__(self, root):
        """初始化应用程序"""
        self.root = root
        self.root.title("简易命令补全工具")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # 设置主题样式
        self.style = ttk.Style()
        try:
            # 尝试使用系统主题
            if 'clam' in self.style.theme_names():
                self.style.theme_use('clam')
        except:
            pass
        
        # 创建主框架
        self.main_frame = ttk.Frame(root, padding="10")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建标题
        self.title_label = ttk.Label(
            self.main_frame, 
            text="简易命令补全工具", 
            font=16
        )
        self.title_label.pack(pady=(0, 10))
        
        # 创建输入区域
        self.input_frame = ttk.Frame(self.main_frame)
        self.input_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.input_label = ttk.Label(self.input_frame, text="输入命令或关键词:")
        self.input_label.pack(anchor=tk.W)
        
        self.input_var = tk.StringVar()
        self.input_entry = ttk.Entry(
            self.input_frame, 
            textvariable=self.input_var, 
            font=12
        )
        self.input_entry.pack(fill=tk.X, pady=(5, 0))
        self.input_entry.bind("<KeyRelease>", self.on_key_release)
        self.input_entry.bind("<Return>", self.on_enter)
        
        # 创建推荐列表区域
        self.recommend_frame = ttk.LabelFrame(self.main_frame, text="推荐结果")
        self.recommend_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # 创建推荐列表
        self.recommend_tree = ttk.Treeview(
            self.recommend_frame, 
            columns=("command", "similarity"), 
            show="headings",
            selectmode="browse"
        )
        
        # 设置列宽和标题
        self.recommend_tree.column("command", width=400, anchor=tk.W)
        self.recommend_tree.column("similarity", width=150, anchor=tk.CENTER)
        
        self.recommend_tree.heading("command", text="命令/关键词")
        self.recommend_tree.heading("similarity", text="相似度")
        
        # 添加滚动条
        self.scrollbar = ttk.Scrollbar(
            self.recommend_frame, 
            orient=tk.VERTICAL, 
            command=self.recommend_tree.yview
        )
        self.recommend_tree.configure(yscroll=self.scrollbar.set)
        
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.recommend_tree.pack(fill=tk.BOTH, expand=True)
        
        # 绑定双击事件
        self.recommend_tree.bind("<Double-1>", self.on_select_recommend)
        
        # 创建操作按钮区域
        self.button_frame = ttk.Frame(self.main_frame)
        self.button_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.execute_button = ttk.Button(
            self.button_frame, 
            text="执行命令", 
            command=self.execute_command
        )
        self.execute_button.pack(side=tk.LEFT, padx=5)
        
        self.clear_button = ttk.Button(
            self.button_frame, 
            text="清空输入", 
            command=self.clear_input
        )
        self.clear_button.pack(side=tk.LEFT, padx=5)
        
        # 创建状态标签
        self.status_var = tk.StringVar()
        self.status_var.set("就绪 - 输入命令或关键词以获取推荐")
        self.status_label = ttk.Label(
            self.main_frame, 
            textvariable=self.status_var, 
            relief=tk.SUNKEN, 
            anchor=tk.W
        )
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)
        
        # 历史记录
        self.history = []
        self.history_index = -1
        
        # 显示所有命令
        self.display_all_commands()
    
    def on_key_release(self, event):
        """按键释放事件处理"""
        # 处理上下箭头键浏览历史
        if event.keysym == 'Up':
            self.navigate_history(-1)
            return
        elif event.keysym == 'Down':
            self.navigate_history(1)
            return
        
        # 其他键触发推荐更新
        self.update_recommendations()
    
    def navigate_history(self, direction):
        """浏览历史命令"""
        if not self.history:
            return
        
        # 更新历史索引
        self.history_index += direction
        
        # 限制索引范围
        if self.history_index < 0:
            self.history_index = len(self.history) - 1
        elif self.history_index >= len(self.history):
            self.history_index = 0
        
        # 设置当前输入为历史命令
        self.input_var.set(self.history[self.history_index])
        self.input_entry.icursor(tk.END)
    
    def update_recommendations(self):
        """更新推荐列表"""
        # 获取用户输入
        text = self.input_var.get().strip()
        
        # 清空现有推荐
        for item in self.recommend_tree.get_children():
            self.recommend_tree.delete(item)
        
        if not text:
            # 如果输入为空，显示所有命令
            self.display_all_commands()
            self.status_var.set("就绪 - 输入命令或关键词以获取推荐")
            return
        
        # 计算相似度
        similarity_scores = []
        
        # 计算与命令的相似度
        for cmd in KEY_COMMANDS:
            similarity = text_matching(text, cmd)
            similarity_scores.append((cmd, similarity, "command"))
        
        # 计算与文档名称的相似度
        for doc in DOCUMENT_NAMES:
            similarity = text_matching(text, doc)
            similarity_scores.append((doc, similarity, "document"))
        
        # 计算与文档内容的相似度（可选，可能会比较慢）
        # 这里我们只计算与文档内容的精确匹配
        for doc_name, content in DOCUMENT_CONTENTS.items():
            if text in content:
                # 如果文本出现在文档内容中，给予较高的相似度
                similarity = 70 + min(30, len(text) * 2)  # 基于文本长度的加分
                similarity_scores.append((f"{doc_name} (内容匹配)", similarity, "content"))
        
        # 按相似度排序，取前10个
        similarity_scores.sort(key=lambda x: x[1], reverse=True)
        top_matches = similarity_scores[:10]
        
        # 更新推荐列表
        for i, (item, score, item_type) in enumerate(top_matches):
            # 根据类型设置不同的标签颜色
            tags = ()
            if item_type == "command":
                tags = ("command",)
            elif item_type == "content":
                tags = ("content",)
            
            self.recommend_tree.insert("", tk.END, values=(item, f"{score:.2f}%"), tags=tags)
        
        # 设置标签颜色
        self.recommend_tree.tag_configure("command", foreground="#0066cc")
        self.recommend_tree.tag_configure("content", foreground="#009900")
        
        # 更新状态
        self.status_var.set(f"找到 {len(top_matches)} 个匹配项")
    
    def display_all_commands(self):
        """显示所有命令"""
        # 清空现有列表
        for item in self.recommend_tree.get_children():
            self.recommend_tree.delete(item)
        
        # 添加所有命令
        for cmd in KEY_COMMANDS:
            self.recommend_tree.insert("", tk.END, values=(cmd, "-"), tags=("command",))
        
        # 添加所有文档
        for doc in DOCUMENT_NAMES:
            self.recommend_tree.insert("", tk.END, values=(doc, "-"))
    
    def on_select_recommend(self, event):
        """选择推荐项时的处理"""
        selection = self.recommend_tree.selection()
        if selection:
            item = selection[0]
            command = self.recommend_tree.item(item, "values")[0]
            
            # 如果是内容匹配，只取文档名称部分
            if "(内容匹配)" in command:
                command = command.split(" (")[0]
            
            # 设置输入框为选中的命令
            self.input_var.set(command)
            # 将光标移到末尾
            self.input_entry.icursor(tk.END)
    
    def on_enter(self, event):
        """按下回车键时执行命令"""
        self.execute_command()
    
    def execute_command(self):
        """执行当前输入的命令"""
        command = self.input_var.get().strip()
        
        if not command:
            messagebox.showwarning("警告", "请输入命令后再执行")
            return
        
        # 添加到历史记录
        if command not in self.history:
            self.history.append(command)
        self.history_index = -1
        
        # 处理命令
        result = self.process_command(command)
        
        # 显示结果
        messagebox.showinfo("命令执行结果", result)
    
    def process_command(self, command):
        """处理命令并返回结果"""
        # 简单的命令处理逻辑
        cmd_parts = command.split()
        main_cmd = cmd_parts[0].lower()
        
        if main_cmd in ['quit', 'exit']:
            if messagebox.askyesno("确认退出", "确定要退出程序吗？"):
                self.root.quit()
            return "命令已取消"
        
        elif main_cmd == 'help':
            return "可用命令:\n" + "\n".join(KEY_COMMANDS)
        
        elif main_cmd == 'list_docs':
            return "可用文档:\n" + "\n".join(DOCUMENT_NAMES)
        
        elif main_cmd == 'search':
            if len(cmd_parts) > 1:
                query = " ".join(cmd_parts[1:])
                # 执行搜索
                results = []
                for doc_name, content in DOCUMENT_CONTENTS.items():
                    similarity = text_matching(query, content)
                    results.append((doc_name, similarity))
                
                # 按相似度排序
                results.sort(key=lambda x: x[1], reverse=True)
                
                # 返回结果
                if results:
                    top_doc, score = results[0]
                    return f"搜索结果:\n最相关文档: {top_doc}\n相似度: {score:.2f}%"
                else:
                    return "未找到相关文档"
            else:
                return "使用方法: search <关键词>"
        
        elif main_cmd == 'about':
            return "简易命令补全工具 v1.0\n\n基于text_matching库的命令推荐系统，\n提供图形用户界面和智能命令补全功能。"
        
        elif main_cmd in KEY_COMMANDS:
            return f"命令 '{main_cmd}' 已执行（示例模式）"
        
        elif command in DOCUMENT_NAMES:
            # 如果输入是文档名称，显示文档内容预览
            content = DOCUMENT_CONTENTS.get(command, "文档内容不存在")
            preview = content[:200] + "..." if len(content) > 200 else content
            return f"文档 '{command}' 预览:\n{preview}"
        
        else:
            # 尝试找到最相似的命令
            similarities = [(cmd, text_matching(command, cmd)) for cmd in KEY_COMMANDS]
            similarities.sort(key=lambda x: x[1], reverse=True)
            
            if similarities and similarities[0][1] > 50:
                closest_cmd, score = similarities[0]
                return f"未知命令 '{command}'\n\n您可能想要执行: {closest_cmd} (相似度: {score:.2f}%)"
            else:
                return f"未知命令 '{command}'\n\n请输入help查看可用命令"
    
    def clear_input(self):
        """清空输入框"""
        self.input_var.set("")
        self.input_entry.focus()
        self.display_all_commands()
        self.status_var.set("就绪 - 输入命令或关键词以获取推荐")

def main():
    """主函数"""
    # 创建主窗口
    root = tk.Tk()
    
    # 创建应用实例
    app = CommandCompletionApp(root)
    
    # 启动主循环
    root.mainloop()

if __name__ == "__main__":
    main()