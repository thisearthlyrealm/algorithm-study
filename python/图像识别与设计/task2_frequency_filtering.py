# -*- coding: utf-8 -*-
"""
题目二：频率域滤波
================================
目标：对 SEM 芯片图像做零填充、中心化、DFT、高斯低通滤波、
IDFT 和裁剪，观察截止频率对降噪与细节保留的影响。

运行：
    python task2_frequency_filtering.py

输入：
    images/task 2.tif
输出：
    figures/fig_task2_pipeline.png         8 个步骤
    figures/fig_task2_cutoff_compare.png   不同截止半径的结果
    output/task2_metrics.json        不同 D0 的熵与平均梯度
"""

from pathlib import Path
import json

import numpy as np
import tifffile
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
IMG_DIR = ROOT / "images"
FIG_DIR = ROOT / "figures"
OUT_DIR = ROOT / "output"
FIG_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False


def read_gray(name: str) -> np.ndarray:
    return tifffile.imread(IMG_DIR / name).astype(np.float64)


def stretch_to_uint8(x: np.ndarray, lo: float = 0.5, hi: float = 99.5) -> np.ndarray:
    a, b = np.percentile(x, [lo, hi])
    if b <= a:
        b = a + 1e-9
    return np.clip((x - a) / (b - a) * 255.0, 0, 255)


def signed_to_uint8(x: np.ndarray, p: float = 99.9) -> np.ndarray:
    scale = np.percentile(np.abs(x), p)
    if scale <= 0:
        scale = 1.0
    return np.clip(128.0 + 127.0 * x / scale, 0, 255)


def log_spectrum(F: np.ndarray) -> np.ndarray:
    """中心化复数频谱 -> 0~255 的对数幅度谱。"""
    mag = np.log1p(np.abs(np.fft.fftshift(F)))
    return mag / max(mag.max(), 1e-12) * 255.0


def gaussian_lowpass(shape, d0: float) -> np.ndarray:
    """在 P×Q 频率矩形中心构造实对称高斯低通滤波器。"""
    P, Q = shape
    yy = np.arange(P)[:, None] - P / 2.0
    xx = np.arange(Q)[None, :] - Q / 2.0
    d2 = yy ** 2 + xx ** 2
    return np.exp(-d2 / (2.0 * d0 ** 2))


def entropy(img: np.ndarray) -> float:
    hist = np.bincount(img.astype(np.uint8).ravel(), minlength=256).astype(np.float64)
    p = hist / hist.sum()
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def mean_gradient(img: np.ndarray) -> float:
    gy, gx = np.gradient(img.astype(np.float64))
    return float(np.mean(np.hypot(gx, gy)))


def filter_by_gaussian(f: np.ndarray, d0: float):
    """执行完整流程：零填充 -> 中心化 -> DFT -> H -> IDFT -> 裁剪。"""
    M, N = f.shape
    P, Q = 2 * M, 2 * N

    # (2) 零填充到 P×Q
    padded = np.zeros((P, Q), dtype=np.float64)
    padded[:M, :N] = f

    # (3) 乘 (-1)^(x+y)，把频谱中心移到 (P/2, Q/2)
    sign = (-1.0) ** (np.arange(P)[:, None] + np.arange(Q)[None, :])
    centered = padded * sign

    # (4) DFT
    F = np.fft.fft2(centered)

    # (5) 实对称高斯低通滤波器
    H = gaussian_lowpass((P, Q), d0)

    # (6) 频域逐点相乘
    G = H * F

    # (7) IDFT，并乘回 (-1)^(x+y) 撤销中心化
    gp = np.fft.ifft2(G).real * sign

    # (8) 取左上角 M×N，得到与输入同尺寸的结果
    out = gp[:M, :N]
    return {
        "padded": padded,
        "centered": centered,
        "F": F,
        "H": H,
        "G": G,
        "gp": gp,
        "out": out,
        "P": P,
        "Q": Q,
    }


def main() -> None:
    f = read_gray("task 2.tif")
    M, N = f.shape
    print(f"输入图像：{f.shape}, 灰度范围 {f.min():.0f}~{f.max():.0f}")

    D0_MAIN = 30.0
    res = filter_by_gaussian(f, D0_MAIN)
    out_disp = stretch_to_uint8(res["out"])

    # ----------------------------------------
    # 图 1：8 个步骤
    # ----------------------------------------
    # 中心化后的像素符号逐点交替，整幅缩略显示会平均成灰色；
    # 这里取左上角 240×320 的局部并用最近邻插值显示，便于看清符号交替。
    centered_crop = signed_to_uint8(res["centered"][:240, :320])
    panels = [
        ("(a) 原图", f),
        ("(b) 零填充", res["padded"]),
        ("(c) 中心化（局部）", centered_crop),
        ("(d) DFT 幅度谱", log_spectrum(res["F"])),
        (f"(e) 高斯低通 H (D0={D0_MAIN:g})", res["H"] * 255.0),
        ("(f) 滤波后频谱", log_spectrum(res["G"])),
        ("(g) IDFT 重建", stretch_to_uint8(res["gp"])),
        ("(h) 裁剪结果", out_disp),
    ]
    fig, axes = plt.subplots(2, 4, figsize=(12, 8), constrained_layout=True)
    for ax, (title, img) in zip(axes.ravel(), panels):
        interpolation = "nearest" if "中心化" in title else "antialiased"
        ax.imshow(img, cmap="gray", vmin=0, vmax=255, interpolation=interpolation)
        ax.set_title(title, fontsize=14)
        ax.axis("off")
    fig.savefig(FIG_DIR / "fig_task2_pipeline.png", dpi=200)
    plt.close(fig)

    # ----------------------------------------
    # 图 2：不同截止半径 D0 的对比
    # ----------------------------------------
    cutoffs = [10, 20, 30, 50]
    cutoff_outputs = {}
    metrics = {"input_shape": list(f.shape), "P": res["P"], "Q": res["Q"],
               "main_d0": D0_MAIN, "cutoff_results": {}}
    for d0 in cutoffs:
        r = filter_by_gaussian(f, d0)
        img = stretch_to_uint8(r["out"])
        cutoff_outputs[d0] = img
        metrics["cutoff_results"][str(d0)] = {
            "entropy": entropy(img),
            "mean_gradient": mean_gradient(img),
            "std": float(img.std()),
        }

    fig, axes = plt.subplots(1, 5, figsize=(12, 3.6), constrained_layout=True)
    axes[0].imshow(f, cmap="gray", vmin=0, vmax=255)
    axes[0].set_title("原图", fontsize=14)
    axes[0].axis("off")
    for ax, d0 in zip(axes[1:], cutoffs):
        ax.imshow(cutoff_outputs[d0], cmap="gray", vmin=0, vmax=255)
        ax.set_title(f"高斯低通 D0={d0}", fontsize=14)
        ax.axis("off")
    fig.savefig(FIG_DIR / "fig_task2_cutoff_compare.png", dpi=200)
    plt.close(fig)

    with open(OUT_DIR / "task2_metrics.json", "w", encoding="utf-8") as fp:
        json.dump(metrics, fp, ensure_ascii=False, indent=2)

    print("题目二完成：fig_task2_pipeline.png, fig_task2_cutoff_compare.png")
    for d0 in cutoffs:
        m = metrics["cutoff_results"][str(d0)]
        print(f"  D0={d0:>2}: 熵={m['entropy']:.3f}, "
              f"平均梯度={m['mean_gradient']:.3f}, 标准差={m['std']:.2f}")


if __name__ == "__main__":
    main()
