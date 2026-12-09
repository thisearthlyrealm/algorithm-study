# -*- coding: utf-8 -*-
"""
题目一：组合使用空间域增强
================================
目标：对骨扫描图像依次使用拉普拉斯、Sobel 梯度、5×5 盒式平滑、
掩蔽模板和 Gamma 校正，突出骨骼细节并扩展灰度动态范围。

运行：
    python task1_spatial_enhancement.py

输入：
    images/task 1.tif
输出：
    figures/fig_task1_pipeline.png   8 个中间步骤
    figures/fig_task1_result.png     原图、最终结果与灰度直方图
    output/task1_metrics.json  关键统计量
"""

from pathlib import Path
import json

import numpy as np
import tifffile
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.ndimage import convolve, sobel, uniform_filter

# ----------------------------------------
# 路径与绘图设置
# ----------------------------------------
ROOT = Path(__file__).resolve().parent
IMG_DIR = ROOT / "images"
FIG_DIR = ROOT / "figures"
OUT_DIR = ROOT / "output"
FIG_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False


# ----------------------------------------
# 工具函数
# ----------------------------------------
def read_gray(name: str) -> np.ndarray:
    """读取灰度 TIFF，并转换为 float64（0~255）。"""
    return tifffile.imread(IMG_DIR / name).astype(np.float64)


def stretch_to_uint8(x: np.ndarray, lo: float = 0.5, hi: float = 99.5) -> np.ndarray:
    """按百分位裁剪后线性拉伸到 0~255，便于显示。"""
    a, b = np.percentile(x, [lo, hi])
    if b <= a:
        b = a + 1e-9
    return np.clip((x - a) / (b - a) * 255.0, 0, 255)


def signed_to_uint8(x: np.ndarray, p: float = 99.5) -> np.ndarray:
    """把含正负值的图像映射到 0~255，128 表示零。"""
    scale = np.percentile(np.abs(x), p)
    if scale <= 0:
        scale = 1.0
    return np.clip(128.0 + 127.0 * x / scale, 0, 255)


def gamma_correct(x: np.ndarray, gamma: float) -> np.ndarray:
    """对 0~255 图像做 Gamma 校正：s = 255*(x/255)^gamma。"""
    return 255.0 * np.power(np.clip(x, 0, 255) / 255.0, gamma)


# ----------------------------------------
# 主流程
# ----------------------------------------
def main() -> None:
    f = read_gray("task 1.tif")
    print(f"输入图像：{f.shape}, 灰度范围 {f.min():.0f}~{f.max():.0f}, "
          f"1%/99% 分位 {np.percentile(f, 1):.0f}/{np.percentile(f, 99):.0f}")

    # (1) 拉普拉斯变换：四邻域模板，突出细节和突变
    laplacian_kernel = np.array([[0, 1, 0],
                                 [1, -4, 1],
                                 [0, 1, 0]], dtype=np.float64)
    lap = convolve(f, laplacian_kernel, mode="reflect")

    # (2) 原图叠加拉普拉斯，恢复背景并增强细节
    f_plus_lap = np.clip(f + lap, 0, 255)

    # (3) Sobel 梯度：分别计算 x/y 方向梯度，再取幅值
    grad_x = sobel(f_plus_lap, axis=1, mode="reflect")
    grad_y = sobel(f_plus_lap, axis=0, mode="reflect")
    grad = np.hypot(grad_x, grad_y)
    grad_disp = stretch_to_uint8(grad)

    # (4) 5×5 盒式滤波：平滑梯度图，抑制噪声对掩蔽模板的影响
    grad_smooth = uniform_filter(grad_disp, size=5, mode="reflect")

    # (5) 拉普拉斯与平滑梯度逐点相乘，得到掩蔽模板
    lap_unit = lap / max(np.max(np.abs(lap)), 1e-12)       # 归一化到 [-1, 1]
    grad_unit = grad_smooth / 255.0                         # 归一化到 [0, 1]
    mask = lap_unit * grad_unit
    mask_scaled = mask / max(np.max(np.abs(mask)), 1e-12) * 255.0

    # (6) 原图与掩蔽模板叠加，得到锐化图像
    sharpened = np.clip(f + mask_scaled, 0, 255)

    # (7) Gamma 校正：gamma < 1 拉伸暗部，扩大灰度动态范围
    gamma = 0.5
    result = gamma_correct(sharpened, gamma)

    # ----------------------------------------
    # 统计量
    # ----------------------------------------
    metrics = {
        "input_shape": list(f.shape),
        "input_min_max": [float(f.min()), float(f.max())],
        "input_percentile_1_99": [float(np.percentile(f, 1)), float(np.percentile(f, 99))],
        "laplacian_min_max": [float(lap.min()), float(lap.max())],
        "gradient_max": float(grad.max()),
        "mask_min_max": [float(mask_scaled.min()), float(mask_scaled.max())],
        "mask_abs_p99": float(np.percentile(np.abs(mask_scaled), 99)),
        "sharpened_min_max": [float(sharpened.min()), float(sharpened.max())],
        "gamma": gamma,
        "result_min_max": [float(result.min()), float(result.max())],
        "result_percentile_1_99": [float(np.percentile(result, 1)), float(np.percentile(result, 99))],
        "laplacian_kernel": laplacian_kernel.tolist(),
    }
    with open(OUT_DIR / "task1_metrics.json", "w", encoding="utf-8") as fp:
        json.dump(metrics, fp, ensure_ascii=False, indent=2)

    # ----------------------------------------
    # 图 1：8 个中间步骤（与指导书预期图对应）
    # ----------------------------------------
    panels = [
        ("(a) 原图", f),
        ("(b) 拉普拉斯变换", signed_to_uint8(lap, p=99.0)),
        ("(c) 原图 + 拉普拉斯", f_plus_lap),
        ("(d) Sobel 梯度幅值", grad_disp),
        ("(e) 5×5 盒式平滑梯度", grad_smooth),
        ("(f) 掩蔽模板", signed_to_uint8(mask_scaled, p=99.0)),
        ("(g) 锐化图像", sharpened),
        (f"(h) Gamma 校正 (gamma={gamma})", result),
    ]
    fig, axes = plt.subplots(2, 4, figsize=(12, 8), constrained_layout=True)
    for ax, (title, img) in zip(axes.ravel(), panels):
        ax.imshow(img, cmap="gray", vmin=0, vmax=255)
        ax.set_title(title, fontsize=14)
        ax.axis("off")
    fig.savefig(FIG_DIR / "fig_task1_pipeline.png", dpi=200)
    plt.close(fig)

    # ----------------------------------------
    # 图 2：原图、最终结果和灰度直方图
    # ----------------------------------------
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.5), constrained_layout=True)
    axes[0].imshow(f, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("原图", fontsize=14)
    axes[0].axis("off")
    axes[1].imshow(result, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title(f"Gamma 校正结果 (gamma={gamma})", fontsize=14)
    axes[1].axis("off")
    axes[2].hist(f.ravel(), bins=256, range=(0, 256), alpha=0.55, label="原图")
    axes[2].hist(result.ravel(), bins=256, range=(0, 256), alpha=0.55, label="校正结果")
    axes[2].set_xlim(0, 255)
    axes[2].set_xlabel("灰度级")
    axes[2].set_ylabel("像素数")
    axes[2].set_title("灰度直方图对比（对数纵轴）", fontsize=14)
    axes[2].set_yscale("log")
    axes[2].legend()
    fig.savefig(FIG_DIR / "fig_task1_result.png", dpi=200)
    plt.close(fig)

    print("题目一完成：fig_task1_pipeline.png, fig_task1_result.png")
    print(f"原图 1%/99% 分位：{metrics['input_percentile_1_99']}")
    print(f"结果 1%/99% 分位：{metrics['result_percentile_1_99']}")


if __name__ == "__main__":
    main()
