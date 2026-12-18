# Laboratorio 7: Segmentación semántica con U-Net

Necesitas Python 3.12 y un entorno virtual. Desde este directorio:

```bash
python -m venv .venv
source .venv/bin/activate  # En PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m jupyterlab lab07.ipynb
```

Ejecuta las celdas en orden. Los datos son sintéticos y se generan al ejecutar el notebook. No necesitas descargar un dataset ni tener GPU. Conserva `metrics.py` junto al notebook.

Al terminar, registra IoU y Dice por clase y confronta las métricas con las predicciones. Propón una variante que cambie un solo factor y compárala con la referencia usando los mismos datos y semillas. No hay un valor de mIoU garantizado.
