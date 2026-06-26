#!/usr/bin/env python3
"""
图片转 PDF 压缩工具 - 精确控制输出 PDF 文件大小
用法示例：
    python img2pdf_compress.py input.jpg output.pdf -s 500        # 压缩到 500 KB
    python img2pdf_compress.py input.png output.pdf -s 1.2 -u mb  # 压缩到 1.2 MB
"""

import argparse
import os
import sys
from io import BytesIO

try:
    from PIL import Image
except ImportError:
    print("错误：请安装 Pillow 库：pip install Pillow")
    sys.exit(1)


def compress_image_to_pdf(
    input_path,
    output_path,
    target_size,
    unit="kb",
    min_quality=20,
    max_quality=95,
    scale_step=0.9,
    min_scale=0.2,
    verbose=True,
):
    """
    将图片压缩并输出为 PDF，控制最终 PDF 文件大小。

    参数：
        input_path  : 输入图片路径
        output_path : 输出 PDF 路径
        target_size : 目标大小数值
        unit        : 单位，'kb' 或 'mb'
        min_quality : 最低 JPEG 质量 (1-100)
        max_quality : 最高 JPEG 质量 (1-100)
        scale_step  : 尺寸每次缩小系数 (例如 0.9 表示缩小到 90%)
        min_scale   : 最小缩放比例（相对于原图）
        verbose     : 是否显示详细信息
    返回：
        最终文件大小（字节），失败返回 None
    """
    if unit.lower() == "mb":
        target_bytes = target_size * 1024 * 1024
    else:
        target_bytes = target_size * 1024

    # 打开并预处理图片（转为 RGB，PDF 不支持透明通道）
    try:
        img = Image.open(input_path)
        if img.mode in ("RGBA", "LA", "P"):
            if verbose:
                print("检测到透明通道，将填充白色背景")
            bg = Image.new("RGB", img.size, (255, 255, 255))
            if img.mode == "P":
                img = img.convert("RGBA")
            bg.paste(img, mask=img.split()[-1] if img.mode == "RGBA" else None)
            img = bg
        elif img.mode != "RGB":
            img = img.convert("RGB")
    except Exception as e:
        print(f"无法打开图片：{e}")
        return None

    # 如果原图已经很小，直接转 PDF 并返回
    with BytesIO() as test_buf:
        img.save(test_buf, format="PDF", quality=95, optimize=True)
        if test_buf.tell() <= target_bytes:
            if verbose:
                print(f"原图直接转 PDF 大小 {test_buf.tell() / 1024:.1f}KB ≤ 目标 {target_bytes / 1024:.1f}KB")
            img.save(output_path, format="PDF", quality=95, optimize=True)
            return test_buf.tell()

    current_scale = 1.0
    best_size = None
    best_quality = None
    best_img = None
    best_scale = 1.0

    # 外层循环：逐渐缩小图片尺寸
    while current_scale >= min_scale:
        # 缩放图片
        new_w = max(32, int(img.width * current_scale))
        new_h = max(32, int(img.height * current_scale))
        if new_w < 32 or new_h < 32:
            break

        resized = img.resize((new_w, new_h), Image.LANCZOS) if current_scale != 1.0 else img

        # 内层二分法：寻找最佳 JPEG 质量（PDF 内部使用 JPEG 压缩）
        lo, hi = min_quality, max_quality
        best_q_for_scale = None
        best_size_for_scale = None

        for _ in range(15):  # 最多 15 次迭代
            if lo > hi:
                break
            mid = (lo + hi) // 2
            buf = BytesIO()
            resized.save(buf, format="PDF", quality=mid, optimize=True)
            size = buf.tell()

            if size <= target_bytes:
                best_q_for_scale = mid
                best_size_for_scale = size
                lo = mid + 1  # 尝试更高质量
            else:
                hi = mid - 1

        if best_q_for_scale is not None:
            # 当前缩放比例下有可行解
            if best_size is None or abs(best_size_for_scale - target_bytes) < abs(best_size - target_bytes):
                best_size = best_size_for_scale
                best_quality = best_q_for_scale
                best_img = resized
                best_scale = current_scale
                if verbose:
                    print(f"缩放 {current_scale:.2f}，质量 {best_quality}，大小 {best_size / 1024:.1f}KB")
                # 如果已经非常接近目标，停止进一步缩小尺寸
                if abs(best_size - target_bytes) < target_bytes * 0.05:
                    break
        current_scale *= scale_step

    # 输出结果
    if best_img is not None:
        best_img.save(output_path, format="PDF", quality=best_quality, optimize=True)
        final_size = os.path.getsize(output_path)
        if verbose:
            print(f"压缩完成：{final_size / 1024:.1f}KB / {target_bytes / 1024:.1f}KB")
            print(f"使用质量 {best_quality}，缩放比例 {best_scale:.2f}")
        return final_size
    else:
        # 保底方案：用最低质量和最小尺寸输出
        if verbose:
            print("无法达到目标大小，使用最低质量 + 最小尺寸输出")
        final_w = max(32, int(img.width * min_scale))
        final_h = max(32, int(img.height * min_scale))
        final_img = img.resize((final_w, final_h), Image.LANCZOS)
        final_img.save(output_path, format="PDF", quality=min_quality, optimize=True)
        final_size = os.path.getsize(output_path)
        if verbose:
            print(f"输出 PDF 大小 {final_size / 1024:.1f}KB（质量={min_quality}，缩放={min_scale}）")
        return final_size


def main():
    parser = argparse.ArgumentParser(description="将图片压缩到指定文件大小并输出为 PDF")
    parser.add_argument("input", help="输入图片路径")
    parser.add_argument("output", help="输出 PDF 路径")
    parser.add_argument("-s", "--size", type=float, required=True, help="目标大小数值")
    parser.add_argument("-u", "--unit", choices=["kb", "mb"], default="kb", help="单位，kb 或 mb (默认 kb)")
    parser.add_argument("--min-quality", type=int, default=20, help="最低 JPEG 质量 (1-100, 默认20)")
    parser.add_argument("--max-quality", type=int, default=95, help="最高 JPEG 质量 (1-100, 默认95)")
    parser.add_argument("--scale-step", type=float, default=0.9, help="每次尺寸缩小系数 (默认0.9)")
    parser.add_argument("--min-scale", type=float, default=0.2, help="最小缩放比例 (默认0.2)")
    parser.add_argument("--quiet", action="store_true", help="静默模式，不输出详细信息")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"错误：输入文件不存在 - {args.input}")
        sys.exit(1)

    if args.size <= 0:
        print("错误：目标大小必须为正数")
        sys.exit(1)

    if not (1 <= args.min_quality <= 100 and 1 <= args.max_quality <= 100):
        print("错误：质量参数必须在 1-100 之间")
        sys.exit(1)

    if args.min_quality > args.max_quality:
        print("错误：min-quality 不能大于 max-quality")
        sys.exit(1)

    compress_image_to_pdf(
        input_path=args.input,
        output_path=args.output,
        target_size=args.size,
        unit=args.unit,
        min_quality=args.min_quality,
        max_quality=args.max_quality,
        scale_step=args.scale_step,
        min_scale=args.min_scale,
        verbose=not args.quiet,
    )


if __name__ == "__main__":
    main()