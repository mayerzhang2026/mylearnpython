#!/usr/bin/env python3
"""
图片压缩工具 - 精确控制输出文件大小
用法示例：
    python image_compressor.py input.jpg output.jpg -s 500       # 压缩到 500KB
    python image_compressor.py input.png output.jpg -s 1.5 -u mb # 压缩到 1.5MB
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


def compress_to_size(
    input_path,
    output_path,
    target_size,
    unit="kb",
    init_quality=85,
    min_quality=20,
    max_quality=95,
    scale_factor=0.9,
    min_scale=0.2,
    verbose=True,
):
    """
    压缩图片到指定文件大小

    参数：
        input_path  : 输入图片路径
        output_path : 输出图片路径（建议 .jpg 格式）
        target_size : 目标大小数值
        unit        : 单位，'kb' 或 'mb'
        init_quality: 初始 JPEG 质量 (1-100)
        min_quality : 最低允许质量
        max_quality : 最高允许质量
        scale_factor: 每次尺寸缩放系数（如 0.9 表示缩小到 90%）
        min_scale   : 最小缩放比例（相对于原图）
        verbose     : 是否显示详细信息
    返回：
        最终文件大小（字节），失败返回 None
    """
    if unit.lower() == "mb":
        target_bytes = target_size * 1024 * 1024
    else:  # kb
        target_bytes = target_size * 1024

    # 打开并预处理图片（转为 RGB，用于 JPEG 压缩）
    try:
        img = Image.open(input_path)
        # 若含透明通道，填充白色背景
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

    original_size = os.path.getsize(input_path)
    if original_size <= target_bytes:
        if verbose:
            print(f"原图大小 {original_size / 1024:.1f}KB ≤ 目标 {target_bytes / 1024:.1f}KB，直接复制")
        with open(input_path, "rb") as src, open(output_path, "wb") as dst:
            dst.write(src.read())
        return original_size

    current_scale = 1.0
    best_size = None
    best_quality = None
    best_image = None

    # 外层循环：逐渐缩小尺寸
    while current_scale >= min_scale:
        # 缩放图片
        new_w = max(16, int(img.width * current_scale))
        new_h = max(16, int(img.height * current_scale))
        if new_w < 16 or new_h < 16:
            break
        resized = img.resize((new_w, new_h), Image.LANCZOS)

        # 内层二分法寻找最佳质量
        lo, hi = min_quality, max_quality
        best_for_scale = None
        best_size_for_scale = None

        for _ in range(15):  # 最多 15 次迭代
            if lo > hi:
                break
            mid = (lo + hi) // 2
            buffer = BytesIO()
            resized.save(buffer, format="JPEG", quality=mid, optimize=True)
            size = buffer.tell()

            if size <= target_bytes:
                best_for_scale = mid
                best_size_for_scale = size
                lo = mid + 1  # 尝试更高质量
            else:
                hi = mid - 1

        if best_for_scale is not None:
            # 当前缩放比例下找到了可行解
            if best_size is None or abs(best_size_for_scale - target_bytes) < abs(best_size - target_bytes):
                best_size = best_size_for_scale
                best_quality = best_for_scale
                best_image = resized
                if verbose:
                    print(f"缩放比例 {current_scale:.2f}，质量 {best_quality}，大小 {best_size / 1024:.1f}KB")
                # 如果大小已经很接近目标，停止继续缩小
                if abs(best_size - target_bytes) < target_bytes * 0.05:
                    break

        current_scale *= scale_factor

    if best_image is not None:
        best_image.save(output_path, format="JPEG", quality=best_quality, optimize=True)
        final_size = os.path.getsize(output_path)
        if verbose:
            print(f"压缩完成：{final_size / 1024:.1f}KB / {target_bytes / 1024:.1f}KB (质量={best_quality}, 缩放={best_image.width / img.width:.2f})")
        return final_size
    else:
        # 完全无法达到目标，输出最差质量+最小尺寸的图片
        if verbose:
            print("无法达到目标大小，将输出最差质量且最小尺寸的图片")
        final_w = max(16, int(img.width * min_scale))
        final_h = max(16, int(img.height * min_scale))
        final_img = img.resize((final_w, final_h), Image.LANCZOS)
        final_img.save(output_path, format="JPEG", quality=min_quality, optimize=True)
        final_size = os.path.getsize(output_path)
        if verbose:
            print(f"输出大小 {final_size / 1024:.1f}KB (质量={min_quality}, 缩放={min_scale})")
        return final_size


def main():
    parser = argparse.ArgumentParser(description="将图片压缩到指定文件大小")
    parser.add_argument("input", help="输入图片路径")
    parser.add_argument("output", help="输出图片路径（建议 .jpg 扩展名）")
    parser.add_argument("-s", "--size", type=float, required=True, help="目标大小数值")
    parser.add_argument("-u", "--unit", choices=["kb", "mb"], default="kb", help="单位，kb 或 mb (默认 kb)")
    parser.add_argument("--min-quality", type=int, default=20, help="最低 JPEG 质量 (1-100, 默认20)")
    parser.add_argument("--max-quality", type=int, default=95, help="最高 JPEG 质量 (1-100, 默认95)")
    parser.add_argument("--scale-factor", type=float, default=0.9, help="尺寸每次缩小系数 (默认0.9)")
    parser.add_argument("--min-scale", type=float, default=0.2, help="最小缩放比例 (默认0.2)")
    parser.add_argument("--quiet", action="store_true", help="静默模式，不输出详细信息")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"错误：输入文件不存在 - {args.input}")
        sys.exit(1)

    if args.size <= 0:
        print("错误：目标大小必须为正数")
        sys.exit(1)

    if args.min_quality < 1 or args.min_quality > 100 or args.max_quality < 1 or args.max_quality > 100:
        print("错误：质量参数必须在 1-100 之间")
        sys.exit(1)

    if args.min_quality > args.max_quality:
        print("错误：min-quality 不能大于 max-quality")
        sys.exit(1)

    compress_to_size(
        input_path=args.input,
        output_path=args.output,
        target_size=args.size,
        unit=args.unit,
        min_quality=args.min_quality,
        max_quality=args.max_quality,
        scale_factor=args.scale_factor,
        min_scale=args.min_scale,
        verbose=not args.quiet,
    )


if __name__ == "__main__":
    main()