import os
import sys
import subprocess
import platform
import tkinter as tk
from tkinter import Menu
from PIL import Image, ImageTk
import logger
from ai import OpenAIAPI

# 工具函数：获取资源路径
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# 创建全局 API 客户端
api_key = "sk-XnbHbzBOmPYGHgL_keGU1srSpvVk8b3jnX0yH8-SBC4k96fw38ZCpgW6Q5k"
client = OpenAIAPI(
    api_key=api_key,
    api_base="https://onehub.t4wefan.pub/v1/chat/completions"
)

@client.register(
    description='系统运行命令,当前系统为 ' + platform.system() + ' 例如:用户:"我的系统架构是什么?",则可调用该函数',
    params_dict={'command': '要运行的命令'},
    return_dict={'value': '命令执行结果'}
)
def run_command(command: str):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return {'value': result.stdout, 'status': 'success' if result.stderr == '' else 'error'}

# AI参数设置对话框（Tkinter Toplevel）
class ModelSettingsDialog(tk.Toplevel):
    def __init__(self, master, ai_settings):
        super().__init__(master)
        self.title("AI 设置")
        self.ai_settings = ai_settings
        self.resizable(False, False)
        
        # 模型选择
        tk.Label(self, text="模型:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.model_entry = tk.Entry(self)
        self.model_entry.insert(0, ai_settings.get("model", "gemini-2.0-pro-exp"))
        self.model_entry.grid(row=0, column=1, padx=5, pady=5)
        
        # Web模式选择
        tk.Label(self, text="Web模式:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.web_var = tk.StringVar(value="True" if ai_settings.get("web", True) else "False")
        self.web_menu = tk.OptionMenu(self, self.web_var, "True", "False")
        self.web_menu.grid(row=1, column=1, padx=5, pady=5)
        
        # 最大Token数
        tk.Label(self, text="最大Token数:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.max_tokens_spin = tk.Spinbox(self, from_=100, to=8000)
        self.max_tokens_spin.delete(0, tk.END)
        self.max_tokens_spin.insert(0, ai_settings.get("max_tokens", 4000))
        self.max_tokens_spin.grid(row=2, column=1, padx=5, pady=5)
        
        # Temperature
        tk.Label(self, text="Temperature:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.temperature_spin = tk.Spinbox(self, from_=0.1, to=1.0, increment=0.1)
        self.temperature_spin.delete(0, tk.END)
        self.temperature_spin.insert(0, ai_settings.get("temperature", 0.7))
        self.temperature_spin.grid(row=3, column=1, padx=5, pady=5)
        
        # 上下文数量
        tk.Label(self, text="上下文数量:").grid(row=4, column=0, sticky="w", padx=5, pady=5)
        self.context_spin = tk.Spinbox(self, from_=1, to=20)
        self.context_spin.delete(0, tk.END)
        self.context_spin.insert(0, ai_settings.get("context", 8))
        self.context_spin.grid(row=4, column=1, padx=5, pady=5)
        
        # Top P
        tk.Label(self, text="Top P:").grid(row=5, column=0, sticky="w", padx=5, pady=5)
        self.top_p_spin = tk.Spinbox(self, from_=0.1, to=1.0, increment=0.1)
        self.top_p_spin.delete(0, tk.END)
        self.top_p_spin.insert(0, ai_settings.get("top_p", 1.0))
        self.top_p_spin.grid(row=5, column=1, padx=5, pady=5)
        
        # Top K
        tk.Label(self, text="Top K:").grid(row=6, column=0, sticky="w", padx=5, pady=5)
        self.top_k_spin = tk.Spinbox(self, from_=1, to=100)
        self.top_k_spin.delete(0, tk.END)
        self.top_k_spin.insert(0, ai_settings.get("top_k", 5))
        self.top_k_spin.grid(row=6, column=1, padx=5, pady=5)
        
        # Presence Penalty
        tk.Label(self, text="Presence Penalty:").grid(row=7, column=0, sticky="w", padx=5, pady=5)
        self.presence_penalty_spin = tk.Spinbox(self, from_=0.0, to=2.0, increment=0.1)
        self.presence_penalty_spin.delete(0, tk.END)
        self.presence_penalty_spin.insert(0, ai_settings.get("presence_penalty", 0))
        self.presence_penalty_spin.grid(row=7, column=1, padx=5, pady=5)
        
        # Frequency Penalty
        tk.Label(self, text="Frequency Penalty:").grid(row=8, column=0, sticky="w", padx=5, pady=5)
        self.frequency_penalty_spin = tk.Spinbox(self, from_=0.0, to=2.0, increment=0.1)
        self.frequency_penalty_spin.delete(0, tk.END)
        self.frequency_penalty_spin.insert(0, ai_settings.get("frequency_penalty", 0))
        self.frequency_penalty_spin.grid(row=8, column=1, padx=5, pady=5)
        
        # Repetition Penalty
        tk.Label(self, text="Repetition Penalty:").grid(row=9, column=0, sticky="w", padx=5, pady=5)
        self.repetition_penalty_spin = tk.Spinbox(self, from_=1.0, to=2.0, increment=0.1)
        self.repetition_penalty_spin.delete(0, tk.END)
        self.repetition_penalty_spin.insert(0, ai_settings.get("repetition_penalty", 1))
        self.repetition_penalty_spin.grid(row=9, column=1, padx=5, pady=5)
        
        # 确认按钮
        self.confirm_button = tk.Button(self, text="确认", command=self.on_confirm)
        self.confirm_button.grid(row=10, column=0, pady=10)
        
        # 清除上下文按钮
        self.clear_context_button = tk.Button(self, text="清除上下文", command=self.clear_context)
        self.clear_context_button.grid(row=10, column=1, pady=10)
    
    def clear_context(self):
        # 清除上下文，如果 client 有对应的关闭方法
        if hasattr(client, "close_websocket"):
            client.close_websocket()
            
    def on_confirm(self):
        self.ai_settings.update({
            "model": self.model_entry.get(),
            "web": True if self.web_var.get() == "True" else False,
            "max_tokens": int(self.max_tokens_spin.get()),
            "temperature": float(self.temperature_spin.get()),
            "context": int(self.context_spin.get()),
            "top_p": float(self.top_p_spin.get()),
            "top_k": int(self.top_k_spin.get()),
            "presence_penalty": float(self.presence_penalty_spin.get()),
            "frequency_penalty": float(self.frequency_penalty_spin.get()),
            "repetition_penalty": float(self.repetition_penalty_spin.get())
        })
        self.destroy()

# 输入对话框
class InputDialog(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("输入对话框")
        self.resizable(False, False)
        self.result = None
        tk.Label(self, text="有什么我可以帮您的吗?").pack(padx=10, pady=10)
        
        self.input_field = tk.Entry(self, width=50)
        self.input_field.pack(padx=10, pady=5)
        
        # 创建按钮框架，添加"确认"和"选项"按钮
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="确认", command=self.on_confirm).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="选项", command=self.open_options).pack(side=tk.LEFT, padx=5)
    
    def on_confirm(self):
        self.result = self.input_field.get()
        self.destroy()
        
    def open_options(self):
        # 调用主窗口中定义的 show_ai_settings 方法来弹出 ModelSettingsDialog
        self.master.show_ai_settings()


# 消息对话框，展示 AI 返回信息
class MessageDialog(tk.Toplevel):
    def __init__(self, master, prompt, ai_settings):
        super().__init__(master)
        self.title("Message")
        self.geometry("400x300")
        
        # 调用全局 client 进行聊天
        response = client.chat(
            prompt=prompt,
            temperature=ai_settings["temperature"],
            max_tokens=ai_settings["max_tokens"],
            model=ai_settings["model"],
            context=ai_settings["context"],
            web=ai_settings["web"],
            top_p=ai_settings["top_p"],
            top_k=ai_settings["top_k"],
            presence_penalty=ai_settings["presence_penalty"],
            frequency_penalty=ai_settings["frequency_penalty"],
            repetition_penalty=ai_settings["repetition_penalty"]
        )
        tk.Label(self, text=response, wraplength=380, justify="left").pack(padx=10, pady=10)

# 主窗口（无边框、总在最前，显示图片）
class TransparentWindow(tk.Tk):
    def __init__(self, image_path):
        super().__init__()
        # AI设置默认参数
        self.ai_settings = {
            "model": "gemini-2.0-pro-exp",
            "web": True,
            "max_tokens": 4000,
            "temperature": 0.7,
            "context": 8,
            "top_p": 1,
            "top_k": 5,
            "presence_penalty": 0,
            "frequency_penalty": 0,
            "repetition_penalty": 1
        }
        
        # 设置无边框窗口与置顶
        self.overrideredirect(True)
        self.wm_attributes("-topmost", True)
        if platform.system() == "Darwin":
            self.configure(bg="systemTransparent")
        elif platform.system() == "Windows":
            self.configure(bg="white")
            self.wm_attributes("-transparentcolor", "white")
        else:
            self.configure(bg="white")

        
        # 加载图片（建议确保 Pillow 库已安装）
        image = Image.open(image_path)
        image = image.resize((200, 200), Image.Resampling.LANCZOS)
        self.photo = ImageTk.PhotoImage(image)
        self.label = tk.Label(self, image=self.photo, bd=0)
        self.label.pack()
        
        # 设置窗口大小与图片一致，并放置在屏幕右下角
        self.geometry("200x200")
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        self.geometry("+{}+{}".format(screen_width - 200, screen_height - 200))

        # 绑定鼠标事件
        self.label.bind("<Button-1>", self.on_click)

    
    def on_click(self, event):
        logger.info("用户点击了图片")
        self.open_dialog()
    
    def show_context_menu(self, event):
        logger.info("显示上下文菜单")
        menu = Menu(self, tearoff=0)
        menu.add_command(label="AI设置", command=self.show_ai_settings)
        menu.tk_popup(event.x_root, event.y_root)
    
    def show_ai_settings(self):
        dlg = ModelSettingsDialog(self, self.ai_settings)
        self.wait_window(dlg)
    
    def clear_context(self):
        # 清除上下文，如果 client 有对应的关闭方法
        if hasattr(client, "close_websocket"):
            client.close_websocket()
    
    def open_dialog(self):
        dlg = InputDialog(self)
        self.wait_window(dlg)
        if dlg.result:
            MessageDialog(self, dlg.result, self.ai_settings)

# 启动函数
def Start():
    image_path = resource_path("assets/image.png")  # 替换为图片的实际路径
    app = TransparentWindow(image_path)
    logger.info("窗口已显示")
    app.mainloop()

if __name__ == "__main__":
    Start()
