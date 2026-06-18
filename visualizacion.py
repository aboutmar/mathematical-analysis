import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    'font.family': 'serif',
    'axes.linewidth': 0.8,
    'axes.edgecolor': '0.3',
    'grid.color': '0.9',
    'grid.linestyle': '--',
    'axes.titlesize': 12,
    'axes.labelsize': 10
})

# 1. Gráfico de discontinuidades de medida cero
def grafico_medida_cero():
    x = np.linspace(0, 1, 1000)
    y = np.sin(4 * np.pi * x)
    
    discontinuidades = np.array([0.2, 0.25, 0.3, 0.7, 0.75, 0.8])
    for d in discontinuidades:
        mask = (x >= d - 0.003) & (x <= d + 0.003)
        y[mask] = np.nan
    
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(x, y, 'k-', linewidth=1.2)
    ax.set_title(r'Función con discontinuidades aisladas $\mathcal{D}$ de medida cero')
    ax.set_xlabel(r'Dominio $x \in [0,1]$')
    ax.set_ylabel(r'$f(x)$')
    ax.grid(True, alpha=0.6)
    plt.tight_layout()
    plt.show()

# 2. Visualización de sumas de Darboux
def sumas_darboux(n):
    a, b = 0, 1
    x = np.linspace(a, b, n + 1)
    f = lambda x: x**2
    
    fig, ax = plt.subplots(figsize=(8, 4))
    x_fino = np.linspace(a, b, 1000)
    ax.plot(x_fino, f(x_fino), 'k-', linewidth=1.5, label=r'$f(x) = x^2$')
    
    for i in range(n):
        xi, xi1 = x[i], x[i+1]
        delta_x = xi1 - xi
        M = f(xi1)
        m = f(xi)
        
        ax.fill_between([xi, xi1], [M, M], [m, m], 
                        color='0.85', edgecolor='0.3', linewidth=0.7)
        ax.fill_between([xi, xi1], [m, m], 0, 
                        color='0.95', edgecolor='0.3', linewidth=0.7)
    
    ax.set_title(rf'Sumas de Darboux ($n = {n}$)')
    ax.set_xlabel(r'$x$')
    ax.set_ylabel(r'$f(x)$')
    ax.grid(True, alpha=0.6)
    ax.legend(loc='upper left')
    plt.tight_layout()
    plt.show()

# 3. Visualización de integración 
def grafico_integracion():
    x = np.linspace(0, 4, 500)
    y = np.sin(x) * np.exp(-0.2*x)
    
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(x, y, 'k-', linewidth=1.5, label=r'$f(x) = e^{-0.2x}\sin(x)$')
    
  
    ax.fill_between(x, y, where=(x >= 1) & (x <= 3), 
                    color='0.9', edgecolor='0.4', hatch='///', alpha=0.7)
 
    ax.axvline(1, color='0.4', linestyle=':', linewidth=1.2)
    ax.axvline(3, color='0.4', linestyle=':', linewidth=1.2)
    ax.text(1.1, 0.8, r'$\displaystyle\int_{1}^{3} f(x)\,dx$', 
            fontsize=14, color='0.3')
    
    ax.set_title("Integración de Función Continua")
    ax.set_xlabel(r'$x$')
    ax.set_ylabel(r'$f(x)$')
    ax.grid(True, alpha=0.6)
    ax.legend(loc='upper right', framealpha=0.9)
    plt.tight_layout()
    plt.show()


grafico_medida_cero()  

for n in [2, 4, 8]:    
    sumas_darboux(n)

grafico_integracion()   

