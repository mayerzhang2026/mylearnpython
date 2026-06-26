#!/usr/bin/env python3
"""
图片压缩工具 - 带图形界面
功能：将图片压缩到指定大小（KB/MB），输出 JPEG 格式
"""

import os
import sys
import threading
from io import BytesIO
from tkinter import *
from tkinter import filedialog, messagebox, ttk

try:
    from PIL import Image
except ImportError:
    # 如果没有 Pillow，弹出错误提示并退出
    root = Tk()
    root.withdraw()
    messagebox.showerror("缺少依赖", "请先安装 Pillow 库：\npip install Pillow")
    sys.exit(1)

# ========== 核心压缩函数（从你之前的代码移植） ==========
def compress_to_size(
    input_path,
    output_path,
    target_size,
    unit="kb",
    min_quality=20,
    max_quality=95,
    scale_factor=0.9,
    min_scale=0.2,
    progress_callback=None,
):
    """
    压缩图片到指定文件大小
    返回最终文件大小（字节），失败返回 None
    """
    if unit.lower() == "mb":
        target_bytes = target_size * 1024 * 1024
    else:
        target_bytes = target_size * 1024

    # 打开并预处理图片
    try:
        img = Image.open(input_path)
        if img.mode in ("RGBA", "LA", "P"):
            bg = Image.new("RGB", img.size, (255, 255, 255))
            if img.mode == "P":
                img = img.convert("RGBA")
            bg.paste(img, mask=img.split()[-1] if img.mode == "RGBA" else None)
            img = bg
        elif img.mode != "RGB":
            img = img.convert("RGB")
    except Exception as e:
        raise Exception(f"无法打开图片：{e}")

    original_size = os.path.getsize(input_path)
    if original_size <= target_bytes:
        # 原图已经符合要求，直接复制
        with open(input_path, "rb") as src, open(output_path, "wb") as dst:
            dst.write(src.read())
        if progress_callback:
            progress_callback(100)
        return original_size

    current_scale = 1.0
    best_size = None
    best_quality = None
    best_image = None

    # 外层：尺寸缩放循环
    scales_tried = 0
    while current_scale >= min_scale:
        new_w = max(16, int(img.width * current_scale))
        new_h = max(16, int(img.height * current_scale))
        if new_w < 16 or new_h < 16:
            break
        resized = img.resize((new_w, new_h), Image.LANCZOS) if current_scale != 1.0 else img

        # 内层：二分法找最佳质量
        lo, hi = min_quality, max_quality
        best_for_scale = None
        best_size_for_scale = None

        for _ in range(15):
            if lo > hi:
                break
            mid = (lo + hi) // 2
            buffer = BytesIO()
            resized.save(buffer, format="JPEG", quality=mid, optimize=True)
            size = buffer.tell()

            if size <= target_bytes:
                best_for_scale = mid
                best_size_for_scale = size
                lo = mid + 1
            else:
                hi = mid - 1

        if best_for_scale is not None:
            if best_size is None or abs(best_size_for_scale - target_bytes) < abs(best_size - target_bytes):
                best_size = best_size_for_scale
                best_quality = best_for_scale
                best_image = resized
                # 如果已经很接近目标，停止继续缩小
                if abs(best_size - target_bytes) < target_bytes * 0.05:
                    break

        # 更新进度（大概值）
        if progress_callback:
            progress_callback(int((1 - current_scale) / (1 - min_scale) * 70 + 10))
        current_scale *= scale_factor
        scales_tried += 1

    if best_image is not None:
        best_image.save(output_path, format="JPEG", quality=best_quality, optimize=True)
        final_size = os.path.getsize(output_path)
        if progress_callback:
            progress_callback(100)
        return final_size
    else:
        # 保底输出
        final_w = max(16, int(img.width * min_scale))
        final_h = max(16, int(img.height * min_scale))
        final_img = img.resize((final_w, final_h), Image.LANCZOS)
        final_img.save(output_path, format="JPEG", quality=min_quality, optimize=True)
        final_size = os.path.getsize(output_path)
        if progress_callback:
            progress_callback(100)
        return final_size


# ========== GUI 界面 ==========
class ImageCompressorApp:
    def __init__(self, root):
        self.root = root
        root.title("ZMX图片压缩工具 - 指定文件大小")
        root.geometry("500x350")
        root.resizable(False, False)

        # 变量
        self.input_path = StringVar()
        self.output_path = StringVar()
        self.target_size = StringVar(value="500")
        self.unit = StringVar(value="kb")
        self.is_running = False

        # 创建界面
        self.create_widgets()

    def create_widgets(self):
        # 输入文件
        Label(self.root, text="输入图片：").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        Entry(self.root, textvariable=self.input_path, width=40).grid(row=0, column=1, padx=5, pady=10)
        Button(self.root, text="浏览", command=self.select_input).grid(row=0, column=2, padx=5, pady=10)

        # 输出文件
        Label(self.root, text="输出图片：").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        Entry(self.root, textvariable=self.output_path, width=40).grid(row=1, column=1, padx=5, pady=10)
        Button(self.root, text="浏览", command=self.select_output).grid(row=1, column=2, padx=5, pady=10)

        # 目标大小
        Label(self.root, text="目标大小：").grid(row=2, column=0, padx=10, pady=10, sticky="w")
        Entry(self.root, textvariable=self.target_size, width=15).grid(row=2, column=1, sticky="w", padx=5, pady=10)
        Radiobutton(self.root, text="KB", variable=self.unit, value="kb").grid(row=2, column=1, padx=80, pady=10)
        Radiobutton(self.root, text="MB", variable=self.unit, value="mb").grid(row=2, column=1, padx=130, pady=10)

        # 压缩按钮
        self.compress_btn = Button(self.root, text="开始压缩", command=self.start_compress, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.compress_btn.grid(row=3, column=0, columnspan=3, pady=15)

        # 进度条
        self.progress = ttk.Progressbar(self.root, orient=HORIZONTAL, length=400, mode='determinate')
        self.progress.grid(row=4, column=0, columnspan=3, pady=10)

        # 状态提示
        self.status_label = Label(self.root, text="就绪", fg="gray")
        self.status_label.grid(row=5, column=0, columnspan=3, pady=5)

    def select_input(self):
        filename = filedialog.askopenfilename(
            title="选择图片",
            filetypes=[("图片文件", "*.jpg *.jpeg *.png *.bmp *.gif"), ("所有文件", "*.*")]
        )
        if filename:
            self.input_path.set(filename)
            # 自动生成输出文件名
            dirname = os.path.dirname(filename)
            basename = os.path.splitext(os.path.basename(filename))[0]
            self.output_path.set(os.path.join(dirname, basename + "_compressed.jpg"))

    def select_output(self):
        filename = filedialog.asksaveasfilename(
            title="保存为",
            defaultextension=".jpg",
            filetypes=[("JPEG 图片", "*.jpg"), ("所有文件", "*.*")]
        )
        if filename:
            self.output_path.set(filename)

    def update_progress(self, value):
        self.progress['value'] = value
        self.root.update_idletasks()

    def start_compress(self):
        if self.is_running:
            messagebox.showwarning("提示", "压缩任务进行中，请稍后")
            return

        input_path = self.input_path.get().strip()
        output_path = self.output_path.get().strip()
        target_size_str = self.target_size.get().strip()
        unit = self.unit.get()

        if not input_path or not os.path.exists(input_path):
            messagebox.showerror("错误", "请选择有效的输入图片")
            return
        if not output_path:
            messagebox.showerror("错误", "请指定输出文件路径")
            return
        try:
            target_size = float(target_size_str)
            if target_size <= 0:
                raise ValueError
        except:
            messagebox.showerror("错误", "目标大小必须是正数")
            return

        # 在新线程中执行压缩，防止界面卡死
        self.is_running = True
        self.compress_btn.config(state=DISABLED, text="压缩中...")
        self.progress['value'] = 0
        self.status_label.config(text="正在压缩，请稍候...", fg="blue")

        thread = threading.Thread(target=self.do_compress, args=(input_path, output_path, target_size, unit))
        thread.daemon = True
        thread.start()

    def do_compress(self, input_path, output_path, target_size, unit):
        try:
            # 调用核心压缩函数，传入进度回调
            final_size = compress_to_size(
                input_path=input_path,
                output_path=output_path,
                target_size=target_size,
                unit=unit,
                min_quality=20,
                max_quality=95,
                scale_factor=0.9,
                min_scale=0.2,
                progress_callback=self.update_progress
            )
            if final_size:
                self.root.after(0, self.compress_success, final_size, target_size, unit)
            else:
                self.root.after(0, self.compress_failed, "压缩失败，请重试")
        except Exception as e:
            self.root.after(0, self.compress_failed, str(e))

    def compress_success(self, final_size, target_size, unit):
        self.is_running = False
        self.compress_btn.config(state=NORMAL, text="开始压缩")
        self.progress['value'] = 100
        if unit == "mb":
            target_show = f"{target_size} MB"
            final_show = f"{final_size / (1024*1024):.2f} MB"
        else:
            target_show = f"{target_size} KB"
            final_show = f"{final_size / 1024:.1f} KB"
        self.status_label.config(text=f"压缩完成！{final_show} (目标 {target_show})", fg="green")
        messagebox.showinfo("完成", f"压缩成功！\n输出大小：{final_show}\n目标大小：{target_show}")

    def compress_failed(self, error_msg):
        self.is_running = False
        self.compress_btn.config(state=NORMAL, text="开始压缩")
        self.progress['value'] = 0
        self.status_label.config(text="压缩失败", fg="red")
        messagebox.showerror("错误", f"压缩失败：{error_msg}")


if __name__ == "__main__":
    root = Tk()
    app = ImageCompressorApp(root)
    root.mainloop()