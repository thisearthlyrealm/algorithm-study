# -*- coding: utf-8 -*-
"""
题目四：彩色图像处理
================================
任务：
  1. 显示 task 4-1 的 R/G/B 分量和 H/S/I 分量；
  2. 用 H、S、I 分量合成伪彩色图；
  3. 对 task 4-2 分别在 RGB 模型和 HSI 模型下做直方图均衡化；
  4. 对 task 4-3 分别在 RGB 模型和 HSI 模型下做平滑；
  5. 对 task 4-3 分别在 RGB 模型和 HSI 模型下做锐化。

运行：
    python task4_color_processing.py

输出：
    figures/fig_task4_components.png
    figures/fig_task4_pseudo.png
    figures/fig_task4_hist_eq.png
    figures/fig_task4_smoothing.png
    figures/fig_task4_sharpening.png
    output/task4_metrics.json
"""

from pathlib import Path
import json

import numpy as np
import tifffile
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter, convolve

ROOT = Path(__file__).resolve().parent
IMG_DIR = ROOT / "images"
FIG_DIR = ROOT / "figures"
OUT_DIR = ROOT / "output"
FIG_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["axes.titlesize"] = 13

EPS = 1e-12


# ----------------------------------------
# RGB <-> HSI
# ----------------------------------------
def rgb_to_hsi(rgb: np.ndarray) -> np.ndarray:
    """RGB[0,1] -> HSI，H、S、I 均在 [0,1]。"""
    rgb = np.asarray(rgb, dtype=np.float64)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    i = (r + g + b) / 3.0
    denom = r + g + b + EPS
    s = np.where(i > EPS, 1.0 - 3.0 * np.minimum(np.minimum(r, g), b) / denom, 0.0)

    num = 0.5 * ((r - g) + (r - b))
    den = np.sqrt((r - g) ** 2 + (r - b) * (g - b)) + EPS
    theta = np.arccos(np.clip(num / den, -1.0, 1.0))
    h = np.where(b <= g, theta / (2.0 * np.pi), 1.0 - theta / (2.0 * np.pi))
    h = np.where(s < 1e-8, 0.0, h)   # 灰度像素的色调无定义，统一置 0
    return np.stack([h, s, i], axis=-1)


def hsi_to_rgb(hsi: np.ndarray) -> np.ndarray:
    """HSI[0,1] -> RGB[0,1]，按色调扇区分段计算。"""
    hsi = np.asarray(hsi, dtype=np.float64)
    h = hsi[..., 0] * 2.0 * np.pi
    s, i = hsi[..., 1], hsi[..., 2]
    r = np.zeros_like(i)
    g = np.zeros_like(i)
    b = np.zeros_like(i)

    m1 = (h >= 0) & (h < 2 * np.pi / 3)
    m2 = (h >= 2 * np.pi / 3) & (h < 4 * np.pi / 3)
    m3 = (h >= 4 * np.pi / 3) & (h < 2 * np.pi)

    hh = h[m1]
    b[m1] = i[m1] * (1 - s[m1])
    r[m1] = i[m1] * (1 + s[m1] * np.cos(hh) / (np.cos(np.pi / 3 - hh) + EPS))
    g[m1] = 3 * i[m1] - (r[m1] + b[m1])

    hh = h[m2] - 2 * np.pi / 3
    r[m2] = i[m2] * (1 - s[m2])
    g[m2] = i[m2] * (1 + s[m2] * np.cos(hh) / (np.cos(np.pi / 3 - hh) + EPS))
    b[m2] = 3 * i[m2] - (r[m2] + g[m2])

    hh = h[m3] - 4 * np.pi / 3
    g[m3] = i[m3] * (1 - s[m3])
    b[m3] = i[m3] * (1 + s[m3] * np.cos(hh) / (np.cos(np.pi / 3 - hh) + EPS))
    r[m3] = 3 * i[m3] - (g[m3] + b[m3])

    return np.clip(np.stack([r, g, b], axis=-1), 0, 1)


# ----------------------------------------
# 直方图均衡化（单通道，输入输出均为 [0,1]）
# ----------------------------------------
def hist_equalize(channel: np.ndarray) -> np.ndarray:
    ch = np.clip(channel, 0, 1)
    q = np.round(ch * 255).astype(np.uint8)
    hist = np.bincount(q.ravel(), minlength=256).astype(np.float64)
    cdf = np.cumsum(hist)
    cdf_min = cdf[cdf > 0][0]
    denom = q.size - cdf_min
    if denom <= 0:
        return ch.copy()
    lut = np.clip((cdf - cdf_min) / denom * 255.0, 0, 255)
    return lut[q] / 255.0


# ----------------------------------------
# 平滑与锐化
# ----------------------------------------
def smooth_rgb(rgb: np.ndarray, size: int = 5) -> np.ndarray:
    return np.stack([uniform_filter(rgb[..., k], size=size, mode="reflect")
                     for k in range(3)], axis=-1)


def laplacian_sharpen(channel: np.ndarray, k: float = 1.0) -> np.ndarray:
    kernel = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]], dtype=np.float64)
    return np.clip(channel + k * convolve(channel, kernel, mode="reflect"), 0, 1)


def sharpen_rgb(rgb: np.ndarray, k: float = 1.0) -> np.ndarray:
    return np.stack([laplacian_sharpen(rgb[..., c], k) for c in range(3)], axis=-1)


# ----------------------------------------
# 展示
# ----------------------------------------
def show_gray(ax, img, title):
    ax.imshow(np.clip(img, 0, 1), cmap="gray", vmin=0, vmax=1)
    ax.set_title(title)
    ax.axis("off")


def show_rgb(ax, img, title):
    ax.imshow(np.clip(img, 0, 1))
    ax.set_title(title)
    ax.axis("off")


def main() -> None:
    metrics = {}

    # ========================================
    # 1. 分量分析 + 2. 伪彩色（task 4-1）
    # ========================================
    rgb1 = tifffile.imread(IMG_DIR / "task 4-1.tif").astype(np.float64) / 255.0
    hsi1 = rgb_to_hsi(rgb1)
    print(f"[4-1] 草莓图：{rgb1.shape}")

    fig, axes = plt.subplots(2, 4, figsize=(14, 7.5), constrained_layout=True)
    show_rgb(axes[0, 0], rgb1, "原图")
    for ax, ch, title in zip(axes[0, 1:], [rgb1[..., 0], rgb1[..., 1], rgb1[..., 2]],
                             ["R 分量", "G 分量", "B 分量"]):
        show_gray(ax, ch, title)
    # H-S-I 直接作为 R-G-B 三个通道，得到伪彩色图
    pseudo = np.stack([hsi1[..., 0], hsi1[..., 1], hsi1[..., 2]], axis=-1)
    show_rgb(axes[1, 0], pseudo, "H-S-I 直接合成伪彩图")
    for ax, ch, title in zip(axes[1, 1:], [hsi1[..., 0], hsi1[..., 1], hsi1[..., 2]],
                             ["H 分量", "S 分量", "I 分量"]):
        show_gray(ax, ch, title)
    fig.savefig(FIG_DIR / "fig_task4_components.png", dpi=200)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), constrained_layout=True)
    show_rgb(axes[0], rgb1, "原图")
    show_rgb(axes[1], pseudo, "H-S-I 分量合成伪彩图")
    fig.savefig(FIG_DIR / "fig_task4_pseudo.png", dpi=200)
    plt.close(fig)

    metrics["components"] = {
        "shape": list(rgb1.shape),
        "H_range": [float(hsi1[..., 0].min()), float(hsi1[..., 0].max())],
        "S_range": [float(hsi1[..., 1].min()), float(hsi1[..., 1].max())],
        "I_range": [float(hsi1[..., 2].min()), float(hsi1[..., 2].max())],
    }

    # ========================================
    # 3. 直方图均衡化（task 4-2）
    # ========================================
    rgb2 = tifffile.imread(IMG_DIR / "task 4-2.tif").astype(np.float64) / 255.0
    hsi2 = rgb_to_hsi(rgb2)
    print(f"[4-2] 香水瓶图：{rgb2.shape}")

    # RGB 模型：对 R、G、B 三个通道分别均衡化
    rgb2_eq = np.stack([hist_equalize(rgb2[..., c]) for c in range(3)], axis=-1)

    # HSI 模型：只均衡化亮度 I，保持 H、S 不变，再转回 RGB
    hsi2_eq = hsi2.copy()
    hsi2_eq[..., 2] = hist_equalize(hsi2[..., 2])
    rgb2_hsi_eq = hsi_to_rgb(hsi2_eq)

    fig, axes = plt.subplots(3, 2, figsize=(14, 10), constrained_layout=True)
    rows = [(rgb2, "原图"), (rgb2_eq, "RGB 模型均衡化"), (rgb2_hsi_eq, "HSI 模型均衡化")]
    for row, (img, title) in enumerate(rows):
        axes[row, 0].imshow(np.clip(img, 0, 1))
        axes[row, 0].set_title(title)
        axes[row, 0].axis("off")
        for c, color in enumerate(["r", "g", "b"]):
            hist = np.bincount((np.clip(img[..., c], 0, 1) * 255).astype(np.uint8).ravel(),
                               minlength=256)
            axes[row, 1].plot(hist, color=color, alpha=0.75, label="RGB"[c])
        # 叠加亮度 I 的直方图；HSI 模型均衡化的正是这个分量
        i_hist = np.bincount((np.clip(img.mean(axis=2), 0, 1) * 255).astype(np.uint8).ravel(),
                             minlength=256)
        axes[row, 1].plot(i_hist, color="k", linestyle="--", linewidth=1.1,
                          alpha=0.8, label="I（亮度）")
        axes[row, 1].set_title(title + " 的 RGB 与 I 直方图")
        axes[row, 1].set_xlim(0, 255)
        axes[row, 1].legend(loc="upper right", fontsize=8)
    fig.savefig(FIG_DIR / "fig_task4_hist_eq.png", dpi=200)
    plt.close(fig)

    metrics["hist_equalization"] = {
        "rgb_vs_hsi_mean_abs_diff": float(np.abs(rgb2_eq - rgb2_hsi_eq).mean()),
        "rgb_vs_hsi_max_abs_diff": float(np.abs(rgb2_eq - rgb2_hsi_eq).max()),
    }

    # ========================================
    # 4. 平滑（task 4-3）
    # ========================================
    rgb3 = tifffile.imread(IMG_DIR / "task 4-3.tif").astype(np.float64) / 255.0
    hsi3 = rgb_to_hsi(rgb3)
    print(f"[4-3] 人像图：{rgb3.shape}")

    # RGB 模型：三个通道分别做 5×5 均值平滑
    rgb3_smooth = smooth_rgb(rgb3, size=5)

    # HSI 模型：只平滑 I 分量，H、S 保持不变
    hsi3_smooth = hsi3.copy()
    hsi3_smooth[..., 2] = uniform_filter(hsi3[..., 2], size=5, mode="reflect")
    rgb3_hsi_smooth = hsi_to_rgb(hsi3_smooth)

    diff_smooth = np.abs(rgb3_smooth - rgb3_hsi_smooth)
    fig, axes = plt.subplots(1, 4, figsize=(13, 4.2), constrained_layout=True)
    show_rgb(axes[0], rgb3, "原图")
    show_rgb(axes[1], rgb3_smooth, "RGB 模型平滑")
    show_rgb(axes[2], rgb3_hsi_smooth, "HSI 模型平滑")
    show_rgb(axes[3], np.clip(diff_smooth * 5, 0, 1), "差异 ×5（RGB - HSI）")
    fig.savefig(FIG_DIR / "fig_task4_smoothing.png", dpi=200)
    plt.close(fig)

    metrics["smoothing"] = {
        "mean_abs_diff": float(diff_smooth.mean()),
        "max_abs_diff": float(diff_smooth.max()),
        "p99_abs_diff": float(np.percentile(diff_smooth, 99)),
    }

    # ========================================
    # 5. 锐化（task 4-3）
    # ========================================
    # RGB 模型：三个通道分别用拉普拉斯算子锐化
    rgb3_sharp = sharpen_rgb(rgb3, k=1.0)

    # HSI 模型：只锐化 I 分量，H、S 保持不变
    hsi3_sharp = hsi3.copy()
    hsi3_sharp[..., 2] = laplacian_sharpen(hsi3[..., 2], k=1.0)
    rgb3_hsi_sharp = hsi_to_rgb(hsi3_sharp)

    diff_sharp = np.abs(rgb3_sharp - rgb3_hsi_sharp)
    fig, axes = plt.subplots(1, 4, figsize=(13, 4.2), constrained_layout=True)
    show_rgb(axes[0], rgb3, "原图")
    show_rgb(axes[1], rgb3_sharp, "RGB 模型锐化")
    show_rgb(axes[2], rgb3_hsi_sharp, "HSI 模型锐化")
    show_rgb(axes[3], np.clip(diff_sharp * 5, 0, 1), "差异 ×5（RGB - HSI）")
    fig.savefig(FIG_DIR / "fig_task4_sharpening.png", dpi=200)
    plt.close(fig)

    metrics["sharpening"] = {
        "mean_abs_diff": float(diff_sharp.mean()),
        "max_abs_diff": float(diff_sharp.max()),
        "p99_abs_diff": float(np.percentile(diff_sharp, 99)),
    }

    with open(OUT_DIR / "task4_metrics.json", "w", encoding="utf-8") as fp:
        json.dump(metrics, fp, ensure_ascii=False, indent=2)

    print("题目四完成：fig_task4_components.png, fig_task4_pseudo.png, "
          "fig_task4_hist_eq.png, fig_task4_smoothing.png, fig_task4_sharpening.png")
    print("  平滑 RGB/HSI 平均绝对差：", round(metrics["smoothing"]["mean_abs_diff"], 4))
    print("  锐化 RGB/HSI 平均绝对差：", round(metrics["sharpening"]["mean_abs_diff"], 4))


if __name__ == "__main__":
    main()
