"""双参数 PyTorch 教学示例：f(x)=w0*x+w1，全梯度 momentum。

这是模拟数据，不是第 1 题的原始 J(w)。
已安装环境运行：D:/Anaconda/envs/deeplearn/python.exe code/momentum.py
"""
import csv
from pathlib import Path

import torch


def f(x, w):
    """两个参数：w[0] 是斜率，w[1] 是截距。"""
    return w[0] * x + w[1]


def loss_function(w, x, y):
    # 半均方误差：J(w) = (1 / (2n)) * sum((f(x_i)-y_i)^2)
    # 每次用全部数据，因此是 full gradient。
    return 0.5 * ((f(x, w) - y) ** 2).mean()


def main():
    # 无噪声数据便于核对：真实直线 y = 2x + 1。
    x = torch.tensor([-1., -0.5, 0., 0.5, 1.], dtype=torch.float64)
    y = 2 * x + 1
    # 同时学习两个参数；最优解应接近 w=[2, 1]。
    # 本例可手算 J(w)=0.25*(w0-2)^2+0.5*(w1-1)^2。
    w = torch.zeros(2, dtype=torch.float64, requires_grad=True)
    v = torch.zeros_like(w)
    eta, mu = 0.5, 0.5
    rows = []
    print(' t          w[0]          w[1]             J(w)')
    for t in range(21):
        loss = loss_function(w, x, y)
        row = (t, w[0].item(), w[1].item(), loss.item())
        rows.append(row)
        if t in {0, 1, 2, 5, 10, 20}:
            print(f'{t:2d}  {row[1]:12.8f}  {row[2]:12.8f}  {row[3]:15.10f}')
        if t == 20:
            break  # t=0 是初始状态，总计只更新 20 次。

        loss.backward()  # 自动计算当前 w 处的梯度，存到 w.grad。
        with torch.no_grad():  # 参数更新本身不加入求导计算图。
            v = mu * v - eta * w.grad
            w += v
        w.grad.zero_()  # PyTorch 默认累加梯度，每轮后必须清零。

    output = Path(__file__).resolve().parent
    for name, header, data in [
        ('momentum_data.csv', ['x', 'y'], zip(x.tolist(), y.tolist())),
        ('momentum_history.csv', ['t', 'w0', 'w1', 'loss'], rows),
    ]:
        with (output / name).open('w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(data)


if __name__ == '__main__':
    main()
