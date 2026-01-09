import os
from asammdf import MDF
import pandas as pd

def process_files():
    data_dir = 'data'
    output_file = 'web/index.html'
    os.makedirs('web', exist_ok=True)
    
    html_content = "<html><head><title>Telemetry Data</title></head><body><h1>Report Telemetria</h1>"

    for file in os.listdir(data_dir):
        if file.endswith(".mf4"):
            path = os.path.join(data_dir, file)
            mdf = MDF(path)
            
            # Esempio: Estraiamo tutti i segnali e creiamo un plot HTML
            # asammdf può esportare direttamente in formato interattivo
            mdf.export(fmt='bokeh', filename='web/plot.html')
            
            html_content += f'<div><h3>File: {file}</h3>'
            html_content += f'<iframe src="plot.html" width="100%" height="500px"></iframe></div>'
    
    html_content += "</body></html>"
    
    with open(output_file, "w") as f:
        f.write(html_content)

if __name__ == "__main__":
    process_files()