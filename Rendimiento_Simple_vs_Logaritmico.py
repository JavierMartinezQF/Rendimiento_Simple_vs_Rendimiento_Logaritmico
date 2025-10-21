import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Definiendo nuestros parámetros

ticker="TSLA"
fecha_inicio="2023-01-01"
fecha_final="2024-01-01"

datos=yf.download(tickers=ticker, start=fecha_inicio, end=fecha_final, interval="1d",
                  auto_adjust=False, multi_level_index=False)

print("Datos de {} 2023".format(ticker))
print("\n")
print(datos.head(10))

## Calculamos el retorno simple

datos["Rendimiento_Simple"]=datos["Close"].pct_change()

# Calculando Rendimiento Logarítmico

datos["Rendimiento_Log"]=np.log(datos["Close"]/datos["Close"].shift(periods=1))

# Datos con Rendimiento Simple y Logarítmico

print(datos[["Rendimiento_Simple","Rendimiento_Log"]])

### Gráficas

plt.figure(figsize=(14,7))

# Gráfico de Rendimiento Simple
plt.subplot(2,1,1)
plt.plot(datos.index, datos["Rendimiento_Simple"], label="Rendimiento Simple", color="blue")
plt.xlabel("Fecha")
plt.ylabel("Rendimiento Simple")
plt.title("Rendimiento Simple")
plt.legend()

# Gráfico de Rendimiento Logarítmico

plt.subplot(2,1,2)
plt.plot(datos.index, datos["Rendimiento_Log"],label="Rendimiento Logarítmico", color="green")
plt.xlabel("Fecha")
plt.ylabel("Rendimiento Logarítmico")
plt.title("Rendimiento Logarítmico")
plt.legend()


plt.tight_layout()
plt.show()

#### Cálculo del rendimiento anualizado


# Rendimiento Simple Anualizado
Rendimiento_Simple_Promedio_Anualizado=datos["Rendimiento_Simple"].mean()*datos.dropna().shape[0]

#Rendimiento Logarítmico Anualizado
Rendimiento_Logaritmico_Promedio_Anualizado= np.exp(datos["Rendimiento_Log"].mean()*datos.dropna().shape[0])-1

# Imprimiendo los rendimientos promedio anualizados
print("El rendimiento Simple Promedio Anualiazado es: {}".format(Rendimiento_Simple_Promedio_Anualizado))
print("El Rendimiento Logarítmico Medio Anualizado es : {}".format(Rendimiento_Logaritmico_Promedio_Anualizado))

# Rendimiento Real

rendimiento_real= datos["Close"].iloc[-1]/datos["Close"].iloc[0] -1

print("Rendimiento Real: {}".format(rendimiento_real))
