
import numpy as np
import matplotlib.pyplot as plt

def mandelbrot(h, w, maxit=50, r=2):
    x = np.linspace(-2.5, 1.5, w)   # 直接用 w 控制宽度
    y = np.linspace(-1.5, 1.5, h)   # 用 h 控制高度
    A, B = np.meshgrid(x, y)
    C = A + B*1j
    z = np.zeros_like(C)
    divtime = maxit + np.zeros(z.shape, dtype=int)

    for i in range(maxit):
        z = z**2 + C
        diverge = np.abs(z) > r
        div_now = diverge & (divtime == maxit)
        divtime[div_now] = i
        z[diverge] = r
    return divtime

plt.figure(figsize=(10, 8))
img = mandelbrot(400, 400, maxit=80)
plt.imshow(img, cmap='hot', extent=[-2.5, 1.5, -1.5, 1.5])
plt.colorbar(label='Iteration count')
plt.title('Mandelbrot Set')
plt.show()