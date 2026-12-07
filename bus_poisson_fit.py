#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
公交车每小时到站数量 —— 泊松分布动态拟合动画

逐帧采集新样本，用全部累积样本做 λ 的 MLE（样本均值），
并实时叠加经验直方图与泊松 PMF。
可选导出 GIF（设置 SAVE_GIF = True）。
"""

from __future__ import annotations

import os

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from scipy.stats import poisson

# ========================= 可调参数 =========================
TRUE_LAMBDA = 6.5          # 模拟真实到站强度（辆/小时）
SAMPLES_PER_FRAME = 3      # 每帧新增观测数
MAX_FRAMES = 120           # 动画帧数（之后循环）
SEED = 42
INTERVAL_MS = 80           # 帧间隔（毫秒）
SAVE_GIF = False           # True 则导出 GIF
GIF_PATH = "bus_poisson_fit.gif"
MAX_K_SHOW = 20            # 横轴展示的最大整数 k


def _setup_chinese_font() -> None:
    """尽量启用可用中文字体，避免标题/标签乱码。"""
    candidates = [
        "PingFang SC",
        "Heiti SC",
        "STHeiti",
        "Songti SC",
        "Arial Unicode MS",
        "Noto Sans CJK SC",
        "Source Han Sans SC",
        "Microsoft YaHei",
        "SimHei",
    ]
    available = {f.name for f in fm.fontManager.ttflist}
    for name in candidates:
        if name in available:
            plt.rcParams["font.sans-serif"] = [name] + plt.rcParams.get(
                "font.sans-serif", []
            )
            break
    plt.rcParams["axes.unicode_minus"] = False  # 负号正常显示


def mle_lambda(samples: np.ndarray) -> float:
    """泊松分布 λ 的 MLE：样本均值。"""
    if samples.size == 0:
        return 0.0
    return float(np.mean(samples))


def main() -> None:
    _setup_chinese_font()
    rng = np.random.default_rng(SEED)

    # 预生成全部帧的新增样本，便于循环播放时确定性重放
    frame_batches = [
        rng.poisson(TRUE_LAMBDA, size=SAMPLES_PER_FRAME) for _ in range(MAX_FRAMES)
    ]

    fig, ax = plt.subplots(figsize=(9, 5.5), dpi=120)
    k_axis = np.arange(0, MAX_K_SHOW + 1)

    # 直方图容器：离散计数，bins 对齐整数边界
    hist_artist = ax.bar(
        k_axis,
        np.zeros_like(k_axis, dtype=float),
        width=0.85,
        align="center",
        alpha=0.6,
        color="steelblue",
        edgecolor="white",
        linewidth=0.6,
        label="经验分布（直方图）",
        zorder=2,
    )

    (pmf_line,) = ax.plot(
        k_axis,
        np.zeros_like(k_axis, dtype=float),
        "o-",
        color="crimson",
        markersize=5,
        linewidth=2.0,
        label="泊松 PMF（MLE 拟合）",
        zorder=3,
    )

    info_box = ax.text(
        0.98,
        0.95,
        "",
        transform=ax.transAxes,
        ha="right",
        va="top",
        fontsize=11,
        family="sans-serif",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="wheat", alpha=0.9),
        zorder=4,
    )

    ax.set_xlim(-0.5, MAX_K_SHOW + 0.5)
    ax.set_ylim(0.0, 0.35)
    ax.set_xticks(k_axis)
    ax.set_xlabel("每小时到站公交车数量")
    ax.set_ylabel("概率 Probability")
    ax.set_title("公交车每小时到站数量——泊松分布动态拟合")
    ax.legend(loc="upper left", framealpha=0.9)
    ax.grid(True, axis="y", alpha=0.3, linestyle="--")
    fig.tight_layout()

    samples = np.array([], dtype=int)

    def init():
        nonlocal samples
        samples = np.array([], dtype=int)
        for rect in hist_artist:
            rect.set_height(0.0)
        pmf_line.set_ydata(np.zeros_like(k_axis, dtype=float))
        info_box.set_text("样本量 n = 0\n拟合 λ = —")
        return (*hist_artist, pmf_line, info_box)

    def update(frame: int):
        nonlocal samples
        # 循环：到末帧后清空再采，实现可循环播放
        if frame == 0:
            samples = np.array([], dtype=int)

        batch = frame_batches[frame]
        samples = np.concatenate([samples, batch])

        # 仅用于绘图的截断计数（真实样本仍全量参与 MLE）
        clipped = samples[samples <= MAX_K_SHOW]
        counts = np.bincount(clipped, minlength=MAX_K_SHOW + 1).astype(float)
        probs = counts / samples.size

        for rect, h in zip(hist_artist, probs):
            rect.set_height(h)

        lam = mle_lambda(samples)
        pmf = poisson.pmf(k_axis, mu=max(lam, 1e-12))
        pmf_line.set_ydata(pmf)

        # 动态纵轴：略高于经验/拟合峰值
        y_max = max(0.12, float(np.max(probs)) * 1.25, float(np.max(pmf)) * 1.25)
        ax.set_ylim(0.0, y_max)

        info_box.set_text(f"样本量 n = {samples.size}\n拟合 λ = {lam:.3f}")
        return (*hist_artist, pmf_line, info_box)

    anim = FuncAnimation(
        fig,
        update,
        init_func=init,
        frames=MAX_FRAMES,
        interval=INTERVAL_MS,
        blit=False,
        repeat=True,  # 循环播放
    )

    if SAVE_GIF:
        # 需要 pillow：pip install pillow
        out = os.path.abspath(GIF_PATH)
        anim.save(out, writer=PillowWriter(fps=max(1, int(1000 / INTERVAL_MS))))
        print(f"GIF 已保存：{out}")

    plt.show()
    # 保持 anim 引用，避免被垃圾回收导致动画停止
    return anim


if __name__ == "__main__":
    main()
