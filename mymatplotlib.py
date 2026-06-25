import matplotlib.pyplot as plt
import numpy as np
import matplotlib.ticker as ticker
from matplot_fmt_pi.ticker import MultiplePi
from scipy.ndimage import label

plt.rcParams['font.sans-serif'] = ['SimHei']  # [reference:4]
# 解决负号 '-' 显示为方块的问题
plt.rcParams['axes.unicode_minus'] = False

# Create a figure containing a single Axes.
fig,ax = plt.subplots()
# Plot some data on the Axes.
ax.plot([1,2,3,4],[1,4,2,3])
# Show the figure.
plt.show()

# ----------------------------------------
fig = plt.figure()# an empty figure with no Axes
fig, ax = plt.subplots()       # a figure with a single Axes
fig, axs = plt.subplots(2, 2)  # a figure with a 2x2 grid of Axes
# a figure with one Axes on the left, and two on the right:
fig, axs = plt.subplot_mosaic([['left', 'right_top'],
                               ['left', 'right_bottom']])
plt.show()


# --------------------------------------------
# 创建画布和坐标轴
fig,ax = plt.subplots(figsize =(6,4))
# 生成数据
x = np.linspace(0,2 * np.pi,100)
x1 = np.sin(x)
y1 = np.cos(x)

# 绘制两条曲线，返回Line2D对象列表
line1, = ax.plot(x,x1,label = 'sin(x)',color ='blue',linestyle ='-')
line2, = ax.plot(x,y1,label ='cos(x)',color ='red',linestyle='--')

# ---- Axes 方法：设置标题和轴标签 ----
ax.set_title('正余弦函数',fontsize = 14)
ax.set_xlabel('x(弧度)',fontsize = 12)
ax.set_ylabel('y',fontsize =12)

# 添加图例
ax.legend()
# 添加标题
ax.set_title("正余弦函数结果图")

# 显示网格
ax.grid(True)
plt.show()

# ---------------------------------------------------------
# Axis 刻度定制（Locator 和 Formatter）
fig,ax = plt.subplots(figsize =(6,4))
x = np.linspace(-2*np.pi,2*np.pi,100)
ax.plot(x,np.sin(x))

# ---- 获取 x 轴和 y 轴的 Axis 对象 ----
xaxis = ax.xaxis
yaxis = ax.yaxis

# 创建管理器，参数 '2' 表示刻度以 π/2 为间隔[reference:2]
pi_manager = MultiplePi(2)
# 同时设置刻度和格式[reference:3]
# locator() 方法：返回一个 Matplotlib 标准的 Locator（定位器） 对象。
# 底层逻辑：这个定位器会接管坐标轴，计算出在当前的坐标范围（比如 [0, 2π]）内，应该在哪几个数值位置画刻度线。
# 具体执行：因为刚才传了 2，定位器会把刻度线画在 x = 0, 1.57, 3.14, 4.71, 6.28 这些浮点数位置上（即 0, π/2, π, 3π/2, 2π）。
ax.xaxis.set_major_locator(pi_manager.locator())
# formatter() 方法：返回一个 Matplotlib 标准的 Formatter（格式化器） 对象。
# 底层逻辑：这个格式化器负责把坐标轴上的原始浮点数（如 1.57），转换成最终显示在图表上的字符串。
ax.xaxis.set_major_formatter(pi_manager.formatter())

#设定 Y 轴主刻度：每隔 0.5 画一条刻度线
ax.yaxis.set_major_locator(ticker.MultipleLocator(0.5))
# 如果你只想在特定的几个数值（比如 0, 0.5, 1, 2）上画刻度：
# ax.yaxis.set_major_locator(ticker.FixedLocator([0, 0.5, 1, 2]))
# 让 Y 轴最多显示 4 个刻度（自动选择 0, 5, 10, 15 等整数位）
# ax.yaxis.set_major_locator(ticker.MaxNLocator(4))

ax.set_title('自定义刻度标签（Π形式）')
ax.grid(True)
plt.show()


# --------------------------------------------------
# Axis 刻度定制（Locator 和 Formatter）
fig1,ax1 = plt.subplots(figsize =(6,4))
x = np.linspace(-2*np.pi,2*np.pi,100)
ax1.plot(x,np.sin(x),label ='sin(x)',linestyle ='-')
ax1.plot(x,np.cos(x),label='cos(x)',linestyle = '--')
# 手动指定合度位置（精确的pi/2位置）
tick_values = [-2 * np.pi,-3/2 * np.pi,-1 * np.pi, -1/2 * np.pi,0, np.pi/2,np.pi,np.pi*3/2,np.pi*2]
ax1.xaxis.set_major_locator(ticker.FixedLocator(tick_values))
# 自定义格式化函数
def pi_formatter(x,pos):
    if x ==0:
        return '0'
    elif x == np.pi/2:
        return r'$\frac{\pi}{2}$'
    elif x == np.pi / -2:
        return r'$\frac{\pi}{-2}$'
    elif x ==np.pi * 1:
        return r'$\pi$'
    elif x == np.pi * -1:
        return r'$-1\pi$'
    elif x ==np.pi * 3/2:
        return r'$\frac{3\pi}{2}$'
    elif x == np.pi * -3 / 2:
        return r'$\frac{3\pi}{-2}$'
    elif x == np.pi * 2:
        return r'$2\pi$'
    elif x == np.pi * -2:
        return r'$-2\pi$'
    else:
        return f'{x/np.pi:.1f}Π'

ax1.xaxis.set_major_formatter(ticker.FuncFormatter(pi_formatter))
ax1.yaxis.set_major_locator(ticker.MultipleLocator(0.5))
ax1.set_title('自定义刻度标签（Π形式）')
ax1.grid(True)
ax1.legend()
plt.show()


import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(6, 4))

# 绘制一个简单的折线
ax.plot([0, 1, 2, 3], [0, 1, 0, 1], 'b-', label='折线')

# ---- 添加各种 Artist ----

# 1. 文本（Text Artist）
ax.text(0.5, 0.8, '我是文本', fontsize=12, color='red',
        bbox=dict(boxstyle="round,pad=0.3", facecolor='yellow', alpha=0.3))

# 2. 箭头（Annotation 是特殊的 Text 加上箭头）
ax.annotate('局部最大值', xy=(2, 1), xytext=(1.5, 1.5),
            arrowprops=dict(facecolor='black', arrowstyle='->'))

# 3. 矩形（Patch Artist）
rect = patches.Rectangle((0.2, 0.2), 0.5, 0.3,
                         linewidth=2, edgecolor='green', facecolor='none')
ax.add_patch(rect)

# 4. 圆形
circle = patches.Circle((2.5, 0.7), 0.2, color='purple', alpha=0.5)
ax.add_patch(circle)

# 5. 添加一条垂直线（Line2D）
ax.axvline(x=1.5, ymin=0.2, ymax=0.8, color='gray', linestyle='--', linewidth=2)

# 设置坐标轴范围
ax.set_xlim(-0.5, 3.5)
ax.set_ylim(-0.5, 1.8)

ax.set_title('多种 Artist 示例')
ax.legend()
plt.show()




np.random.seed(19680801)  # seed the random number generator.
rg1 =np.random.default_rng(10)
data = {'a': np.arange(50),     # 'a': 0, 1, 2, ..., 49
        'c': rg1.integers(0, 50, 50),  # 'c': 50个 0~49 的随机整数
        'd': rg1.standard_normal(50)}  # 'd': 50个标准正态分布随机数
data['b'] = data['a'] + 10 * rg1.standard_normal(50) # 'b': 'a' 加上随机噪声（标准差10）
data['d'] = np.abs(data['d']) * 100  # 'd': 取绝对值并放大100倍（全部变为正数）

fig, ax = plt.subplots(figsize=(5, 2.7), layout='constrained')
ax.scatter('a', 'b', c='c', s='d', data=data)
ax.set_xlabel('entry a')
ax.set_ylabel('entry b')
plt.show()