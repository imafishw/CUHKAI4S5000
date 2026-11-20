"""Homework 4, Question 3: full-gradient momentum.
"""
import numpy as np
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def loss(w, x, y):
    # J = (J1 + J2)/2，其中 Jn = (预测值 - 标签)^2/2。
    return 0.5 * np.mean((x @ w - y) ** 2)


def gradient(w, x, y):
    # 每轮使用全部两条样本，除以样本数得到平均梯度。
    return x.T @ (x @ w - y) / len(y)


def main():
    x = np.array([[1., 0.], [1., 2.]])
    y = np.array([1., 3.])
    w = np.zeros(2)
    v = np.zeros(2)
    eta, mu = 0.5, 0.5
    history = []
    print(' t          w[0]          w[1]             J(w)')
    for t in range(21):
        history.append([t, *w, loss(w, x, y)])
        # t=0 是更新前；t=20 是完成第 20 次更新后。
        if t in {0, 1, 2, 5, 10, 20}:
            print(f'{t:2d}  {w[0]:12.8f}  {w[1]:12.8f}  {loss(w, x, y):15.10f}')
        if t == 20:
            break
        grad = gradient(w, x, y)  # 必须在旧 w 处计算梯度。
        v = mu * v - eta * grad
        w = w + v

    # 保存全部状态：初始状态 + 20 次更新，共 21 个点。
    history = np.asarray(history)
    output = Path(__file__).resolve().parent
    np.savetxt(output / 'homework4_q3_history.csv', history,
               delimiter=',', header='t,w0,w1,loss', comments='')
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
    axes[0].semilogy(history[:, 0], history[:, 3], 'o-', color='tab:blue')
    axes[0].set(title='Full-data loss (log scale)', xlabel='Update t', ylabel='J(w)')
    axes[1].plot(history[:, 0], history[:, 1], 'o-', label='w[0]')
    axes[1].plot(history[:, 0], history[:, 2], 's-', label='w[1]')
    axes[1].axhline(1, color='gray', linestyle='--', label='Optimum = 1')
    axes[1].set(title='Parameter convergence', xlabel='Update t', ylabel='Parameter value')
    axes[1].legend()
    for ax in axes:
        ax.set_xticks(range(0, 21, 2))
        ax.grid(True, alpha=0.25)
    fig.suptitle('Momentum: 2 samples, 20 updates (learning rate = 0.5, momentum = 0.5)')
    fig.tight_layout()
    fig.savefig(output / 'homework4_q3.png', dpi=180)
    plt.close(fig)
    print('Saved homework4_q3.png and homework4_q3_history.csv in code folder.')


if __name__ == '__main__':
    main()
