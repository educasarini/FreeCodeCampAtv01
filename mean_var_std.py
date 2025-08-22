# Importo biblioteca Numpy
import numpy as np

# Defino função Calculate com lista tendo exatamente 9 números obrigatoriamente
def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    # Transformo em matriz 3x3
    matriz = np.array(list).reshape(3, 3)

    # Cálculo da média, variância, desvio padrão, máximo, mínimo e soma
    estatistics = {
            'mean': [
                matriz.mean(axis=0).tolist(),
                matriz.mean(axis=1).tolist(),
                matriz.mean().item()
            ],
            'variance': [
                matriz.var(axis=0).tolist(),
                matriz.var(axis=1).tolist(),
                matriz.var().item()
            ],
            'standard deviation': [
                matriz.std(axis=0).tolist(),
                matriz.std(axis=1).tolist(),
                matriz.std().item()
            ],
            'max': [
                matriz.max(axis=0).tolist(),
                matriz.max(axis=1).tolist(),
                matriz.max().item()
            ],
            'min': [
                matriz.min(axis=0).tolist(),
                matriz.min(axis=1).tolist(),
                matriz.min().item()
            ],
            'sum': [
                matriz.sum(axis=0).tolist(),
                matriz.sum(axis=1).tolist(),
                matriz.sum().item()
            ]
        }

    # Retorna dicionário com listas   
    return estatistics