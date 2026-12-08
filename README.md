# 泊松分布动态拟合演示｜Poisson Fit Demo

一个教学用的小型可视化项目：逐步生成“每小时公交到站数量”的**模拟样本**，用样本均值估计泊松分布参数 λ，并比较经验直方图与拟合 PMF。

**当前状态：可运行的演示原型。** 示例中的公交数量完全由程序模拟，不来自真实线路、车辆、乘客或运营数据；它不是到站预测服务，也不包含统计置信区间或真实数据导入。

## 快速开始

### 浏览器版

直接打开 [`index.html`](index.html)。页面为单文件实现，无需安装依赖或连接网络。

### Python / Matplotlib 版

需要 Python 3.10+：

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python bus_poisson_fit.py
```

脚本默认弹出动画窗口。如需保存 GIF，在脚本顶部把 `SAVE_GIF` 设为 `True`；输出文件名由 `GIF_PATH` 控制。

运行样本均值估计的自动化检查：

```bash
python -m unittest discover -s tests
```

这些检查覆盖 λ 的最大似然估计与固定种子的模拟样本，不会启动图形窗口；它们不能代替 Matplotlib 窗口和 GIF 导出的人工验收。

## 示例参数和计算

- 模拟设定：真实 λ = 6.5 辆/小时，随机种子为 42。
- 每帧新增 3 个独立泊松样本，共 120 帧后循环。
- 每一步用已累计样本的均值作为 λ 的最大似然估计，再绘制经验概率和泊松 PMF。
- 横轴只显示 0–20；超出范围的样本仍参与 λ 估计，不显示在图中。

## 数据与隐私

项目不访问网络、不调用 API、不保存用户数据。所有样本都在本机浏览器或 Python 进程中生成；关闭页面或程序后不保留模拟状态。

## 目录

```text
index.html          离线浏览器动画
bus_poisson_fit.py  Matplotlib 动画脚本
requirements.txt    Python 依赖
tests/              样本均值估计与确定性模拟测试
```

## 限制

- 输入分布固定为一个泊松分布，暂不支持上传或粘贴真实数据。
- 动画仅展示样本均值估计的收敛过程，不评估过度离散、时间相关性、季节性或线路差异。
- λ 是演示参数，不代表任何真实公交线路的到站率。

问题反馈请在 GitHub Issues 提供 Python/系统版本、复现步骤和错误信息。贡献前请说明改动目的，并确认新增数据、字体或素材的再分发权。

## 参考与许可

图表说明方式参考 [Plotly.py](https://github.com/plotly/plotly.py) 的公开图表文档；本项目没有复制其代码或素材。参考核查日期、Stars、许可证及借鉴范围见 [DESIGN_REFERENCES.md](DESIGN_REFERENCES.md)。

原创代码采用 MIT 许可证；项目未捆绑第三方图像、字体、数据或音频。依赖和范围说明见 [LICENSE-SCOPE.md](LICENSE-SCOPE.md)。
