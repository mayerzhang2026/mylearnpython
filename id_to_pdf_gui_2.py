"""
身份证 → A4 PDF（圆角 + 白边，扫描件效果）
依赖：pip install Pillow customtkinter opencv-python numpy
"""

import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageOps, ImageDraw
import customtkinter as ctk

try:
    import cv2
    import numpy as np
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


# ==================== 图像处理核心 ====================

def order_points(pts):
    rect = np.zeros((4, 2), dtype="float32")
    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]
    rect[2] = pts[np.argmax(s)]
    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]
    rect[3] = pts[np.argmax(diff)]
    return rect


def four_point_transform(image, pts):
    rect = order_points(pts)
    (tl, tr, br, bl) = rect
    widthA = np.linalg.norm(br - bl)
    widthB = np.linalg.norm(tr - tl)
    maxWidth = max(int(widthA), int(widthB))
    heightA = np.linalg.norm(tr - br)
    heightB = np.linalg.norm(tl - bl)
    maxHeight = max(int(heightA), int(heightB))
    dst = np.array([[0, 0], [maxWidth - 1, 0],
                    [maxWidth - 1, maxHeight - 1], [0, maxHeight - 1]], dtype="float32")
    M = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))
    return warped


def detect_id_card(image_path):
    """
    检测身份证区域，返回校正后的 PIL 图像。
    返回 (pil_image, status_message)
    """
    if not CV2_AVAILABLE:
        img = Image.open(image_path).convert("RGB")
        img.thumbnail((1200, 1200))
        return img, "OpenCV未安装，使用原图缩放"

    img_cv = cv2.imread(image_path)
    if img_cv is None:
        raise ValueError("无法读取图片")

    orig = img_cv.copy()

    # 增强对比度
    lab = cv2.cvtColor(orig, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    l_enhanced = clahe.apply(l)
    lab_enhanced = cv2.merge((l_enhanced, a, b))
    enhanced = cv2.cvtColor(lab_enhanced, cv2.COLOR_LAB2BGR)
    gray = cv2.cvtColor(enhanced, cv2.COLOR_BGR2GRAY)

    # 多级边缘检测
    median = np.median(gray)
    lower = int(max(0, 0.7 * median))
    upper = int(min(255, 1.3 * median))
    edged1 = cv2.Canny(gray, lower, upper)
    edged2 = cv2.Canny(gray, 30, 100)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    gradient = cv2.morphologyEx(gray, cv2.MORPH_GRADIENT, kernel)
    edged3 = cv2.Canny(gradient, 30, 100)
    edged = cv2.bitwise_or(edged1, edged2)
    edged = cv2.bitwise_or(edged, edged3)
    kernel_dilate = np.ones((3, 3), np.uint8)
    edged = cv2.dilate(edged, kernel_dilate, iterations=1)

    contours, _ = cv2.findContours(edged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        edged_fallback = cv2.Canny(gray, 30, 100)
        contours, _ = cv2.findContours(edged_fallback, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            raise ValueError("未检测到任何轮廓")

    contours = sorted(contours, key=cv2.contourArea, reverse=True)
    id_ratio = 1.586
    target_contour = None
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < 5000:
            continue
        x, y, w, h = cv2.boundingRect(cnt)
        aspect = w / h if h > 0 else 0
        if 0.8 * id_ratio < aspect < 1.4 * id_ratio:
            target_contour = cnt
            break
    if target_contour is None:
        target_contour = contours[0]

    peri = cv2.arcLength(target_contour, True)
    approx = cv2.approxPolyDP(target_contour, 0.02 * peri, True)
    if len(approx) != 4:
        hull = cv2.convexHull(target_contour)
        approx = cv2.approxPolyDP(hull, 0.02 * peri, True)
        if len(approx) != 4:
            rect = cv2.minAreaRect(target_contour)
            box = cv2.boxPoints(rect)
            box = np.int0(box)
            approx = box
            if len(approx) != 4:
                x, y, w, h = cv2.boundingRect(target_contour)
                approx = np.array([[x, y], [x+w, y], [x+w, y+h], [x, y+h]], dtype=np.int32)

    pts = approx.reshape(4, 2).astype("float32")
    warped = four_point_transform(orig, pts)

    warped_rgb = cv2.cvtColor(warped, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(warped_rgb)

    return pil_img, "✅ 检测成功，已去除背景"


def make_rounded_corners(image, radius=30):
    """
    将图像四角变成圆角，圆角区域设为白色。
    """
    mask = Image.new("L", image.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([(0, 0), image.size], radius=radius, fill=255)
    result = image.copy()
    result.putalpha(mask)
    white_bg = Image.new("RGB", image.size, "white")
    if result.mode == "RGBA":
        r, g, b, a = result.split()
        white_bg.paste(result, (0, 0), mask=a)
    else:
        white_bg.paste(result, (0, 0))
    return white_bg


def create_a4_page(id1_pil, id2_pil, output_path, page_width=800, border_pixels=20, radius=30):
    """
    生成单页A4 PDF：
    1. 缩放身份证内容至统一宽度
    2. 添加白色边框
    3. 应用圆角处理
    4. 上下居中排列
    """
    page_height = int(page_width * 1.414)
    target_width = int(page_width * 0.7)

    # 缩放内容
    id1 = id1_pil.copy()
    id2 = id2_pil.copy()
    id1.thumbnail((target_width, page_height), Image.LANCZOS)
    id2.thumbnail((target_width, page_height), Image.LANCZOS)

    # 添加白色边框
    id1_bordered = ImageOps.expand(id1, border=border_pixels, fill='white')
    id2_bordered = ImageOps.expand(id2, border=border_pixels, fill='white')

    # 应用圆角
    id1_rounded = make_rounded_corners(id1_bordered, radius)
    id2_rounded = make_rounded_corners(id2_bordered, radius)

    w1, h1 = id1_rounded.size
    w2, h2 = id2_rounded.size

    spacing = int(page_height * 0.08)
    total_height = h1 + spacing + h2
    top_margin = (page_height - total_height) // 2

    canvas = Image.new("RGB", (page_width, page_height), "white")
    canvas.paste(id1_rounded, ((page_width - w1) // 2, top_margin))
    canvas.paste(id2_rounded, ((page_width - w2) // 2, top_margin + h1 + spacing))

    canvas.save(output_path, format="PDF", quality=95, optimize=True)
    return canvas


# ==================== GUI 界面 ====================

class IDToA4PDFApp:
    def __init__(self, root):
        self.root = root
        root.title("身份证 → A4 PDF (圆角+白边)")
        root.geometry("580x520")
        root.resizable(False, False)

        self.image1_path = tk.StringVar()
        self.image2_path = tk.StringVar()
        self.output_pdf_path = tk.StringVar()

        ctk.CTkLabel(root, text="身份证照片 → 单页 A4 PDF", font=("Arial", 18, "bold")).pack(pady=15)

        # 文件选择区域
        frame1 = ctk.CTkFrame(root)
        frame1.pack(pady=8, padx=20, fill="x")
        ctk.CTkLabel(frame1, text="正面照片：", width=80).pack(side="left", padx=5)
        ctk.CTkEntry(frame1, textvariable=self.image1_path, width=250).pack(side="left", padx=5)
        ctk.CTkButton(frame1, text="浏览", command=self.browse_image1, width=80).pack(side="left", padx=5)

        frame2 = ctk.CTkFrame(root)
        frame2.pack(pady=8, padx=20, fill="x")
        ctk.CTkLabel(frame2, text="反面照片：", width=80).pack(side="left", padx=5)
        ctk.CTkEntry(frame2, textvariable=self.image2_path, width=250).pack(side="left", padx=5)
        ctk.CTkButton(frame2, text="浏览", command=self.browse_image2, width=80).pack(side="left", padx=5)

        frame3 = ctk.CTkFrame(root)
        frame3.pack(pady=8, padx=20, fill="x")
        ctk.CTkLabel(frame3, text="输出 PDF：", width=80).pack(side="left", padx=5)
        ctk.CTkEntry(frame3, textvariable=self.output_pdf_path, width=250).pack(side="left", padx=5)
        ctk.CTkButton(frame3, text="保存为", command=self.browse_output, width=80).pack(side="left", padx=5)

        # 参数调节
        param_frame = ctk.CTkFrame(root)
        param_frame.pack(pady=10, padx=20, fill="x")

        # 白边宽度
        ctk.CTkLabel(param_frame, text="白边宽度(像素)：").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.border_var = tk.IntVar(value=20)
        ctk.CTkSlider(param_frame, from_=5, to=50, number_of_steps=45, variable=self.border_var, width=150).grid(row=0, column=1, padx=5, pady=5)
        self.border_label = ctk.CTkLabel(param_frame, text="20")
        self.border_label.grid(row=0, column=2, padx=5, pady=5)
        self.border_var.trace("w", lambda *args: self.border_label.configure(text=str(self.border_var.get())))

        # 圆角半径
        ctk.CTkLabel(param_frame, text="圆角半径(像素)：").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.radius_var = tk.IntVar(value=30)
        ctk.CTkSlider(param_frame, from_=5, to=80, number_of_steps=75, variable=self.radius_var, width=150).grid(row=1, column=1, padx=5, pady=5)
        self.radius_label = ctk.CTkLabel(param_frame, text="30")
        self.radius_label.grid(row=1, column=2, padx=5, pady=5)
        self.radius_var.trace("w", lambda *args: self.radius_label.configure(text=str(self.radius_var.get())))

        # 生成按钮
        self.generate_btn = ctk.CTkButton(
            root, text="生成 PDF", command=self.generate_pdf,
            font=("Arial", 14, "bold"), height=40, corner_radius=8
        )
        self.generate_btn.pack(pady=20)

        # 状态栏
        self.status_label1 = ctk.CTkLabel(root, text="就绪", text_color="gray")
        self.status_label1.pack(pady=2)
        self.status_label2 = ctk.CTkLabel(root, text="", text_color="gray")
        self.status_label2.pack(pady=2)

        if not CV2_AVAILABLE:
            self.status_label1.configure(text="⚠️ OpenCV未安装，将无法去除背景", text_color="orange")

    def browse_image1(self):
        f = filedialog.askopenfilename(filetypes=[("图片", "*.jpg *.jpeg *.png *.bmp *.gif"), ("所有", "*.*")])
        if f:
            self.image1_path.set(f)

    def browse_image2(self):
        f = filedialog.askopenfilename(filetypes=[("图片", "*.jpg *.jpeg *.png *.bmp *.gif"), ("所有", "*.*")])
        if f:
            self.image2_path.set(f)

    def browse_output(self):
        f = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF", "*.pdf"), ("所有", "*.*")])
        if f:
            self.output_pdf_path.set(f)

    def update_status(self, text, color="gray", line=1):
        if line == 1:
            self.status_label1.configure(text=text, text_color=color)
        else:
            self.status_label2.configure(text=text, text_color=color)
        self.root.update()

    def generate_pdf(self):
        p1 = self.image1_path.get().strip()
        p2 = self.image2_path.get().strip()
        out = self.output_pdf_path.get().strip()
        if not os.path.exists(p1):
            messagebox.showerror("错误", "请选择有效的正面照片")
            return
        if not os.path.exists(p2):
            messagebox.showerror("错误", "请选择有效的反面照片")
            return
        if not out:
            messagebox.showerror("错误", "请指定输出路径")
            return
        if os.path.dirname(out) and not os.path.exists(os.path.dirname(out)):
            messagebox.showerror("错误", "输出目录不存在")
            return

        border = self.border_var.get()
        radius = self.radius_var.get()
        self.generate_btn.configure(state="disabled", text="处理中...")
        self.update_status("正在处理...", "blue", 1)
        self.update_status("", "gray", 2)
        threading.Thread(target=self._process, args=(p1, p2, out, border, radius), daemon=True).start()

    def _process(self, p1, p2, out, border, radius):
        try:
            self.root.after(0, lambda: self.update_status("正在裁剪正面...", "blue", 1))
            try:
                id1, status1 = detect_id_card(p1)
                self.root.after(0, lambda: self.update_status(f"正面: {status1}", "green", 2))
            except Exception as e:
                self.root.after(0, lambda: self.update_status(f"正面裁剪失败: {e}", "orange", 2))
                id1 = Image.open(p1).convert("RGB")
                id1.thumbnail((1200, 1200))

            self.root.after(0, lambda: self.update_status("正在裁剪反面...", "blue", 1))
            try:
                id2, status2 = detect_id_card(p2)
                self.root.after(0, lambda: self.update_status(f"反面: {status2}", "green", 2))
            except Exception as e:
                self.root.after(0, lambda: self.update_status(f"反面裁剪失败: {e}", "orange", 2))
                id2 = Image.open(p2).convert("RGB")
                id2.thumbnail((1200, 1200))

            self.root.after(0, lambda: self.update_status("正在生成PDF（圆角+白边）...", "blue", 1))
            create_a4_page(id1, id2, out, page_width=800, border_pixels=border, radius=radius)

            self.root.after(0, self._success, out)

        except Exception as e:
            self.root.after(0, self._error, str(e))

    def _success(self, out):
        self.generate_btn.configure(state="normal", text="生成 PDF")
        self.update_status(f"✅ 成功生成 PDF: {os.path.basename(out)}", "green", 1)
        messagebox.showinfo("完成", f"PDF 已保存至：\n{out}")

    def _error(self, msg):
        self.generate_btn.configure(state="normal", text="生成 PDF")
        self.update_status(f"❌ 失败: {msg}", "red", 1)
        messagebox.showerror("错误", f"生成失败：\n{msg}")


if __name__ == "__main__":
    root = ctk.CTk()
    app = IDToA4PDFApp(root)
    root.mainloop()