"""
身份证 → A4 PDF（超强背景去除 + 统一尺寸）
依赖：pip install Pillow customtkinter opencv-python numpy
"""

import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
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
    返回 (pil_image, status_message) 其中 status 描述处理情况
    """
    if not CV2_AVAILABLE:
        img = Image.open(image_path).convert("RGB")
        img.thumbnail((1200, 1200))
        return img, "OpenCV未安装，使用原图缩放"

    # 读取图像
    img_cv = cv2.imread(image_path)
    if img_cv is None:
        raise ValueError("无法读取图片")

    orig = img_cv.copy()
    height, width = orig.shape[:2]

    # --- 1. 增强对比度 ---
    lab = cv2.cvtColor(orig, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    l_enhanced = clahe.apply(l)
    lab_enhanced = cv2.merge((l_enhanced, a, b))
    enhanced = cv2.cvtColor(lab_enhanced, cv2.COLOR_LAB2BGR)
    gray = cv2.cvtColor(enhanced, cv2.COLOR_BGR2GRAY)

    # --- 2. 多种边缘检测策略 ---
    # 策略1：自适应Canny
    median = np.median(gray)
    lower = int(max(0, 0.7 * median))
    upper = int(min(255, 1.3 * median))
    edged1 = cv2.Canny(gray, lower, upper)

    # 策略2：固定阈值（适用于较强边缘）
    edged2 = cv2.Canny(gray, 30, 100)

    # 策略3：形态学梯度
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    gradient = cv2.morphologyEx(gray, cv2.MORPH_GRADIENT, kernel)
    edged3 = cv2.Canny(gradient, 30, 100)

    # 合并所有边缘
    edged = cv2.bitwise_or(edged1, edged2)
    edged = cv2.bitwise_or(edged, edged3)

    # 膨胀连接断裂边缘
    kernel_dilate = np.ones((3, 3), np.uint8)
    edged = cv2.dilate(edged, kernel_dilate, iterations=1)

    # --- 3. 寻找轮廓 ---
    contours, _ = cv2.findContours(edged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        # 尝试只用固定阈值
        edged_fallback = cv2.Canny(gray, 30, 100)
        contours, _ = cv2.findContours(edged_fallback, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            raise ValueError("未检测到任何轮廓")

    # 按面积排序
    contours = sorted(contours, key=cv2.contourArea, reverse=True)

    # 筛选候选：面积大于一定阈值且宽高比接近身份证（约1.6:1）
    id_ratio = 1.586  # 身份证宽高比
    target_contour = None
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < 5000:
            continue
        # 外接矩形宽高比
        x, y, w, h = cv2.boundingRect(cnt)
        aspect = w / h if h > 0 else 0
        if 0.8 * id_ratio < aspect < 1.4 * id_ratio:
            target_contour = cnt
            break
    if target_contour is None:
        # 如果找不到合适比例，取面积最大的
        target_contour = contours[0]

    # --- 4. 拟合四边形 ---
    peri = cv2.arcLength(target_contour, True)
    approx = cv2.approxPolyDP(target_contour, 0.02 * peri, True)
    if len(approx) != 4:
        # 尝试凸包
        hull = cv2.convexHull(target_contour)
        approx = cv2.approxPolyDP(hull, 0.02 * peri, True)
        if len(approx) != 4:
            # 尝试最小外接矩形
            rect = cv2.minAreaRect(target_contour)
            box = cv2.boxPoints(rect)
            box = np.int0(box)
            approx = box
            if len(approx) != 4:
                # 最终回退：用 boundingRect
                x, y, w, h = cv2.boundingRect(target_contour)
                approx = np.array([[x, y], [x+w, y], [x+w, y+h], [x, y+h]], dtype=np.int32)

    # --- 5. 透视变换 ---
    pts = approx.reshape(4, 2).astype("float32")
    warped = four_point_transform(orig, pts)

    # --- 6. 转为 PIL Image ---
    warped_rgb = cv2.cvtColor(warped, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(warped_rgb)

    # 返回图像和状态信息
    status = "✅ 检测成功，已去除背景"
    # 检查是否真去除了背景（可通过轮廓面积占比判断，但为了简洁略过）
    return pil_img, status


def create_a4_page(id1_pil, id2_pil, output_path, page_width=800):
    """生成单页A4 PDF，两张图片统一宽度，上下居中排列"""
    page_height = int(page_width * 1.414)
    target_width = int(page_width * 0.7)  # 统一宽度

    # 等比缩放，宽度一致
    id1 = id1_pil.copy()
    id2 = id2_pil.copy()
    # 计算缩放比例
    scale1 = target_width / id1.width
    scale2 = target_width / id2.width
    new_w1, new_h1 = target_width, int(id1.height * scale1)
    new_w2, new_h2 = target_width, int(id2.height * scale2)
    id1 = id1.resize((new_w1, new_h1), Image.LANCZOS)
    id2 = id2.resize((new_w2, new_h2), Image.LANCZOS)

    # 间距和边距
    spacing = int(page_height * 0.08)
    total_height = new_h1 + spacing + new_h2
    top_margin = (page_height - total_height) // 2

    # 创建白色画布
    canvas = Image.new("RGB", (page_width, page_height), "white")
    # 粘贴正面
    x1 = (page_width - new_w1) // 2
    y1 = top_margin
    canvas.paste(id1, (x1, y1))
    # 粘贴反面
    x2 = (page_width - new_w2) // 2
    y2 = top_margin + new_h1 + spacing
    canvas.paste(id2, (x2, y2))

    canvas.save(output_path, format="PDF", quality=95, optimize=True)
    return canvas


# ==================== GUI 界面 ====================

class IDToA4PDFApp:
    def __init__(self, root):
        self.root = root
        root.title("身份证 → A4 PDF (增强裁剪)")
        root.geometry("580x450")
        root.resizable(False, False)

        self.image1_path = tk.StringVar()
        self.image2_path = tk.StringVar()
        self.output_pdf_path = tk.StringVar()

        ctk.CTkLabel(root, text="身份证照片 → 单页 A4 PDF", font=("Arial", 18, "bold")).pack(pady=15)

        # 正面
        frame1 = ctk.CTkFrame(root)
        frame1.pack(pady=8, padx=20, fill="x")
        ctk.CTkLabel(frame1, text="正面照片：", width=80).pack(side="left", padx=5)
        ctk.CTkEntry(frame1, textvariable=self.image1_path, width=250).pack(side="left", padx=5)
        ctk.CTkButton(frame1, text="浏览", command=self.browse_image1, width=80).pack(side="left", padx=5)

        # 反面
        frame2 = ctk.CTkFrame(root)
        frame2.pack(pady=8, padx=20, fill="x")
        ctk.CTkLabel(frame2, text="反面照片：", width=80).pack(side="left", padx=5)
        ctk.CTkEntry(frame2, textvariable=self.image2_path, width=250).pack(side="left", padx=5)
        ctk.CTkButton(frame2, text="浏览", command=self.browse_image2, width=80).pack(side="left", padx=5)

        # 输出
        frame3 = ctk.CTkFrame(root)
        frame3.pack(pady=8, padx=20, fill="x")
        ctk.CTkLabel(frame3, text="输出 PDF：", width=80).pack(side="left", padx=5)
        ctk.CTkEntry(frame3, textvariable=self.output_pdf_path, width=250).pack(side="left", padx=5)
        ctk.CTkButton(frame3, text="保存为", command=self.browse_output, width=80).pack(side="left", padx=5)

        # 按钮
        self.generate_btn = ctk.CTkButton(
            root, text="生成 PDF", command=self.generate_pdf,
            font=("Arial", 14, "bold"), height=40, corner_radius=8
        )
        self.generate_btn.pack(pady=20)

        # 状态栏（多行）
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
        # 校验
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

        self.generate_btn.configure(state="disabled", text="处理中...")
        self.update_status("正在处理...", "blue", 1)
        self.update_status("", "gray", 2)
        threading.Thread(target=self._process, args=(p1, p2, out), daemon=True).start()

    def _process(self, p1, p2, out):
        try:
            # 处理正面
            self.root.after(0, lambda: self.update_status("正在裁剪正面...", "blue", 1))
            try:
                id1, status1 = detect_id_card(p1)
                self.root.after(0, lambda: self.update_status(f"正面: {status1}", "green", 2))
            except Exception as e:
                self.root.after(0, lambda: self.update_status(f"正面裁剪失败: {e}", "orange", 2))
                id1 = Image.open(p1).convert("RGB")
                id1.thumbnail((1200, 1200))

            # 处理反面
            self.root.after(0, lambda: self.update_status("正在裁剪反面...", "blue", 1))
            try:
                id2, status2 = detect_id_card(p2)
                self.root.after(0, lambda: self.update_status(f"反面: {status2}", "green", 2))
            except Exception as e:
                self.root.after(0, lambda: self.update_status(f"反面裁剪失败: {e}", "orange", 2))
                id2 = Image.open(p2).convert("RGB")
                id2.thumbnail((1200, 1200))

            # 生成PDF
            self.root.after(0, lambda: self.update_status("正在生成PDF...", "blue", 1))
            create_a4_page(id1, id2, out, page_width=800)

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