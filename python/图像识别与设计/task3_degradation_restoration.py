# -*- coding: utf-8 -*-
"""
题目三：图像退化与复原
================================
本脚本包含两个子任务：
  A. 对航拍图 task 3-1.tif 加高斯噪声，用湍流模型退化，
     再比较全频段逆滤波与不同截止半径 D0 的低通限制逆滤波。
  B. 对书封 task 3-2.tif 加噪，用匀速直线运动模型退化，
     再比较直接逆滤波与不同参数 K 的维纳滤波。

运行：
    python task3_degradation_restoration.py

输出：
    figures/fig_task3_turbulence.png
    figures/fig_task3_motion.png
    output/task3_metrics.json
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

RNG = np.random.default_rng(2026)   # 固定随机种子，保证结果可复现


def read_gray(name: str) -> np.ndarray:
    return tifffile.imread(IMG_DIR / name).astype(np.float64)


def psnr(a: np.ndarray, b: np.ndarray) -> float:
    mse = np.mean((a.astype(np.float64) - b.astype(np.float64)) ** 2)
    return float(10.0 * np.log10(255.0 ** 2 / max(mse, 1e-12)))


def stretch_to_uint8(x: np.ndarray, lo: float = 0.5, hi: float = 99.5) -> np.ndarray:
    """仅用于显示：按百分位拉伸，避免维纳结果整体偏暗。"""
    a, b = np.percentile(x, [lo, hi])
    if b <= a:
        b = a + 1e-9
    return np.clip((x - a) / (b - a) * 255.0, 0, 255)


def centered_coords(shape):
    M, N = shape
    yy = np.arange(M)[:, None] - M / 2.0
    xx = np.arange(N)[None, :] - N / 2.0
    return yy, xx


def turbulence_transfer(shape, k: float = 0.0025) -> np.ndarray:
    """湍流退化模型 H(u,v)=exp(-k(u^2+v^2)^(5/6))，坐标以频率矩形中心为原点。"""
    yy, xx = centered_coords(shape)
    d2 = yy ** 2 + xx ** 2
    return np.exp(-k * np.power(d2, 5.0 / 6.0))


def motion_transfer(shape, a: float, b: float, T: float = 1.0) -> np.ndarray:
    """匀速直线运动模型 H(u,v)=T·sinc(u a+v b)·exp(-jpi*(u a+v b))。

    这里 u、v 用“每像素周期数”表示，a、b 为两个方向上的移动像素数。
    """
    M, N = shape
    yy = (np.arange(M)[:, None] - M / 2.0) / M
    xx = (np.arange(N)[None, :] - N / 2.0) / N
    ua_vb = yy * a + xx * b
    return T * np.sinc(ua_vb) * np.exp(-1j * np.pi * ua_vb)


def inverse_filter(G: np.ndarray, H: np.ndarray, d0: float | None = None,
                   eps: float = 1e-30) -> np.ndarray:
    """逆滤波；d0 不为 None 时用理想低通限制频率范围。"""
    ratio = G / np.where(np.abs(H) > eps, H, eps)
    if d0 is not None:
        yy, xx = centered_coords(H.shape)
        ratio = ratio * (np.sqrt(yy ** 2 + xx ** 2) <= d0)
    return np.clip(np.fft.ifft2(np.fft.ifftshift(ratio)).real, 0, 255)


def wiener_filter(G: np.ndarray, H: np.ndarray, K: float) -> np.ndarray:
    """维纳滤波 F_hat = H*/(|H|^2+K) · G。"""
    W = np.conj(H) / (np.abs(H) ** 2 + K)
    return np.clip(np.fft.ifft2(np.fft.ifftshift(W * G)).real, 0, 255)


def main() -> None:
    metrics = {}

    # ========================================
    # A. 湍流退化 + 逆滤波
    # ========================================
    f = read_gray("task 3-1.tif")
    print(f"[A] 航拍图：{f.shape}, 灰度 {f.min():.0f}~{f.max():.0f}")

    H_turb = turbulence_transfer(f.shape, k=0.0025)
    # (1) 按指导书先在原图上加高斯噪声，再做傅里叶变换和湍流退化
    f_noisy = np.clip(f + RNG.normal(0, 2.0, f.shape), 0, 255)
    F = np.fft.fftshift(np.fft.fft2(f_noisy))
    blurred = np.fft.ifft2(np.fft.ifftshift(H_turb * F)).real
    # 退化后再叠加观测噪声，用于体现逆滤波对高频噪声的放大
    deg_turb = np.clip(blurred + RNG.normal(0, 4.0, f.shape), 0, 255)
    G_turb = np.fft.fftshift(np.fft.fft2(deg_turb))

    inv_full = inverse_filter(G_turb, H_turb, d0=None)
    inv_40 = inverse_filter(G_turb, H_turb, d0=40)
    inv_60 = inverse_filter(G_turb, H_turb, d0=60)
    inv_150 = inverse_filter(G_turb, H_turb, d0=150)

    fig, axes = plt.subplots(2, 3, figsize=(11, 8), constrained_layout=True)
    panels = [
        ("原图", f),
        ("湍流退化 + 噪声", deg_turb),
        ("逆滤波（全频段）", inv_full),
        ("逆滤波 D0=40（模糊）", inv_40),
        ("逆滤波 D0=60（较清晰）", inv_60),
        ("逆滤波 D0=150（噪声放大）", inv_150),
    ]
    for ax, (title, img) in zip(axes.ravel(), panels):
        ax.imshow(img, cmap="gray", vmin=0, vmax=255)
        ax.set_title(title, fontsize=14)
        ax.axis("off")
    fig.savefig(FIG_DIR / "fig_task3_turbulence.png", dpi=200)
    plt.close(fig)

    metrics["turbulence"] = {
        "k": 0.0025,
        "noise_sigma_before_blur": 2.0,
        "noise_sigma_after_blur": 4.0,
        "psnr": {
            "degraded": psnr(deg_turb, f),
            "inverse_full": psnr(inv_full, f),
            "inverse_d0_40": psnr(inv_40, f),
            "inverse_d0_60": psnr(inv_60, f),
            "inverse_d0_150": psnr(inv_150, f),
        },
        "std": {
            "degraded": float(deg_turb.std()),
            "inverse_full": float(inv_full.std()),
            "inverse_d0_40": float(inv_40.std()),
            "inverse_d0_60": float(inv_60.std()),
            "inverse_d0_150": float(inv_150.std()),
        },
    }

    # ========================================
    # B. 匀速直线运动退化 + 逆滤波 / 维纳滤波
    # ========================================
    g = read_gray("task 3-2.tif")
    print(f"[B] 书封图：{g.shape}, 灰度 {g.min():.0f}~{g.max():.0f}")

    noisy = np.clip(g + RNG.normal(0, 3.0, g.shape), 0, 255)
    F2 = np.fft.fftshift(np.fft.fft2(noisy))
    H_motion = motion_transfer(g.shape, a=25.0, b=25.0, T=1.0)
    blurred2 = np.fft.ifft2(np.fft.ifftshift(H_motion * F2)).real
    # 运动模糊后再叠加一次观测噪声，使逆滤波的病态性更接近实际
    deg_motion = np.clip(blurred2 + RNG.normal(0, 3.0, g.shape), 0, 255)
    G_motion = np.fft.fftshift(np.fft.fft2(deg_motion))

    # 直接逆滤波在 H ~ 0 处会除零；用 1e-6 做数值保护，结果仍会被噪声主导
    inv_motion = inverse_filter(G_motion, H_motion, d0=None, eps=1e-6)
    wiener_results = {}
    for K in [1e-4, 1e-3, 1e-2]:
        wiener_results[K] = wiener_filter(G_motion, H_motion, K)

    fig, axes = plt.subplots(2, 3, figsize=(12, 7.5), constrained_layout=True)
    panels = [
        ("原图", g),
        ("加噪 + 运动模糊", deg_motion),
        ("逆滤波（eps=1e-6）", inv_motion),
    ] + [(f"维纳滤波 K={K:g}", stretch_to_uint8(wiener_results[K])) for K in [1e-4, 1e-3, 1e-2]]
    for ax, (title, img) in zip(axes.ravel(), panels):
        ax.imshow(img, cmap="gray", vmin=0, vmax=255)
        ax.set_title(title, fontsize=14)
        ax.axis("off")
    fig.savefig(FIG_DIR / "fig_task3_motion.png", dpi=200)
    plt.close(fig)

    metrics["motion"] = {
        "a": 25.0,
        "b": 25.0,
        "T": 1.0,
        "noise_sigma": 3.0,
        "psnr": {"degraded": psnr(deg_motion, g), "inverse": psnr(inv_motion, g),
                 **{f"wiener_k_{K:g}": psnr(wiener_results[K], g) for K in wiener_results}},
        "std": {"degraded": float(deg_motion.std()), "inverse": float(inv_motion.std()),
                **{f"wiener_k_{K:g}": float(wiener_results[K].std()) for K in wiener_results}},
    }

    with open(OUT_DIR / "task3_metrics.json", "w", encoding="utf-8") as fp:
        json.dump(metrics, fp, ensure_ascii=False, indent=2)

    print("题目三完成：fig_task3_turbulence.png, fig_task3_motion.png")
    print("  湍流 PSNR：", {k: round(v, 2) for k, v in metrics["turbulence"]["psnr"].items()})
    print("  运动 PSNR：", {k: round(v, 2) for k, v in metrics["motion"]["psnr"].items()})


if __name__ == "__main__":
    main()
