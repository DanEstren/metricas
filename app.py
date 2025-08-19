# Projeto: Cálculo de Métricas de Avaliação de Classificação

# Funções para cálculo das métricas
def sensibilidade(vp, fn):
    return vp / (vp + fn) if (vp + fn) > 0 else 0

def especificidade(vn, fp):
    return vn / (vn + fp) if (vn + fp) > 0 else 0

def acuracia(vp, vn, fp, fn):
    return (vp + vn) / (vp + vn + fp + fn)

def precisao(vp, fp):
    return vp / (vp + fp) if (vp + fp) > 0 else 0

def fscore(vp, fp, fn):
    p = precisao(vp, fp)
    s = sensibilidade(vp, fn)
    return (2 * p * s) / (p + s) if (p + s) > 0 else 0


# Exemplo de matriz de confusão arbitrária
# VP = 50, VN = 40, FP = 10, FN = 5
vp, vn, fp, fn = 50, 40, 10, 5

# Cálculo das métricas
print("Matriz de Confusão:")
print(f"VP={vp}, VN={vn}, FP={fp}, FN={fn}\n")

print(f"Sensibilidade:  {sensibilidade(vp, fn):.2f}")
print(f"Especificidade: {especificidade(vn, fp):.2f}")
print(f"Acurácia:       {acuracia(vp, vn, fp, fn):.2f}")
print(f"Precisão:       {precisao(vp, fp):.2f}")
print(f"F-score:        {fscore(vp, fp, fn):.2f}")
