# Trajectory prediction

A minimal illustration of a planar forecasting method and a proposed three-dimensional extension. The example follows a synthetic animation curve in local Cartesian units. It uses only the Python 3.10+ standard library.

## Run and inspect

Run `python motion.py` to compare residual weights of 0, 0.5 and 1 for two dimensions and three dimensions. Run `python -m unittest discover -v` for irregular sample intervals, invalid axes, horizon validation and error calculation.

## What the original design explored

The design review distinguished a candidate generator with a ranker from direct regression of continuous displacement. The second route encodes a history, builds a motion prior for each horizon and estimates a residual. For a spatial extension, observations, priors, targets, normalization and the final projection all need a consistent additional coordinate. The original materials discussed possible model training and an autoregressive direction separately. Neither a trained checkpoint nor a 3D training result is available here.

## Public demonstration

Pass increasing (time, coordinates) pairs to `predict`. Coordinates must use a common frame. The routine validates the full track and takes its last three observations. It estimates velocity over each adjacent interval, computes the acceleration from the interval midpoints and extrapolates the most recent position. The correction uses acceleration times half the product of the horizon and the horizon plus the last interval. The weight is bounded from zero to one. Input times and offsets must use the same unit.

The function returns absolute positions in horizon order. `score` reports mean Euclidean displacement error and the final error. In the synthetic quadratic example the full correction recovers the curve exactly. Differencing amplifies noise. Before comparing learned residuals, split by whole tracks, fit scaling on the training portion and report errors at each horizon. Do not interpret a perfect polynomial fixture as a real-world result.

## 中文说明

11 月的两份方法说明分别研究了二维预测与三维迁移。公开示例用合成动画轨迹展示速度先验、残差修正和平均位移误差。运行 `python motion.py` 可以比较两种维度和三档权重。原有训练数据和模型参数不在仓库内，三维训练仍属方案阶段。

## Related work

[Project directory and development notes](https://github.com/ethanShen1017/engineering-projects) · [MIT license](LICENSE)
