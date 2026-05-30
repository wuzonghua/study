import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button

# 初始参数
F0 = 10    # 拉力 (kN)，支持正负（拉/压）
L0 = 1000  # 原长 (mm)
A0 = 200   # 截面积 (mm²)
E0 = 206000 # 弹性模量 (MPa，钢材典型值)

# 创建图形与坐标轴
fig, ax = plt.subplots(figsize=(10, 6))
plt.subplots_adjust(left=0.1, bottom=0.35)

# 绘制初始杆件与受力箭头
rod, = ax.plot([0, L0], [0, 0], 'b-', linewidth=8, label='杆件')
force_arrow_left = ax.arrow(-50, 0, -50, 0, head_width=20, head_length=30, fc='orange', ec='orange')
force_arrow_right = ax.arrow(L0+50, 0, 50, 0, head_width=20, head_length=30, fc='orange', ec='orange')

# 设置坐标轴
ax.set_xlim(-200, L0 + 200)
ax.set_ylim(-100, 100)
ax.set_xlabel('长度 (mm)')
ax.set_ylabel('')
ax.grid(True, alpha=0.3)
ax.legend()

# 滑块区域设置
ax_F = plt.axes([0.1, 0.2, 0.8, 0.03])
ax_L = plt.axes([0.1, 0.15, 0.8, 0.03])
ax_A = plt.axes([0.1, 0.1, 0.8, 0.03])
ax_E = plt.axes([0.1, 0.05, 0.8, 0.03])

# 创建滑块
s_F = Slider(ax=ax_F, label='拉力 F (kN)', valmin=-50, valmax=50, valinit=F0, valstep=1)
s_L = Slider(ax=ax_L, label='原长 L (mm)', valmin=100, valmax=2000, valinit=L0, valstep=10)
s_A = Slider(ax=ax_A, label='截面积 A (mm²)', valmin=10, valmax=1000, valinit=A0, valstep=10)
s_E = Slider(ax=ax_E, label='弹性模量 E (MPa)', valmin=10000, valmax=300000, valinit=E0, valstep=1000)

# 更新函数
def update(val):
    F = s_F.val * 1000       # 转换为N
    L = s_L.val / 1000       # 转换为m
    A = s_A.val / 1e6        # 转换为m²
    E = s_E.val * 1e6        # 转换为Pa

    # 计算应力和变形
    sigma = F / A / 1e6 if A != 0 else 0    # MPa
    deltaL = (F * L) / (E * A) * 1000 if (E*A) != 0 else 0  # mm

    # 变形放大系数（方便可视化）
    scale = 100
    deformed_length = s_L.val + deltaL * scale
    rod.set_data([0, deformed_length], [0, 0])

    # 更新受力箭头和杆件颜色
    global force_arrow_left, force_arrow_right
    force_arrow_left.remove()
    force_arrow_right.remove()

    if F > 0:
        # 受拉状态
        force_arrow_left = ax.arrow(-50, 0, -50, 0, head_width=20, head_length=30, fc='orange', ec='orange')
        force_arrow_right = ax.arrow(deformed_length + 50, 0, 50, 0, head_width=20, head_length=30, fc='orange', ec='orange')
        rod.set_color('blue')
    elif F < 0:
        # 受压状态
        force_arrow_left = ax.arrow(-50, 0, 50, 0, head_width=20, head_length=30, fc='red', ec='red')
        force_arrow_right = ax.arrow(deformed_length + 50, 0, -50, 0, head_width=20, head_length=30, fc='red', ec='red')
        rod.set_color('red')
    else:
        # 不受力状态
        force_arrow_left = ax.arrow(-50, 0, 0, 0, head_width=20, head_length=30, fc='gray', ec='gray')
        force_arrow_right = ax.arrow(deformed_length + 50, 0, 0, 0, head_width=20, head_length=30, fc='gray', ec='gray')
        rod.set_color('gray')

    # 更新标题（显示关键结果）
    ax.set_title(f'轴向拉压杆模拟\n应力σ={sigma:.2f} MPa | 变形ΔL={deltaL:.4f} mm\n（变形效果放大100倍，真实变形见数值）')
    fig.canvas.draw_idle()

# 绑定更新函数
s_F.on_changed(update)
s_L.on_changed(update)
s_A.on_changed(update)
s_E.on_changed(update)

# 重置按钮
reset_ax = plt.axes([0.8, 0.25, 0.1, 0.04])
button = Button(reset_ax, '重置', color='lightgoldenrodyellow', hovercolor='0.975')

def reset(event):
    s_F.reset()
    s_L.reset()
    s_A.reset()
    s_E.reset()
button.on_clicked(reset)

plt.show()
