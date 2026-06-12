from flask import Flask
import pandas as pd
import numpy as np

app = Flask(__name__)

@app.route('/')
def home():
    np.random.seed(42)
    data = {
        'ID_Mahasiswa': ['MHS01', 'MHS02', 'MHS03', 'MHS04', 'MHS05'],
        'Nilai_Tugas': np.random.randint(75, 100, 5),
        'Nilai_Ujian': np.random.randint(70, 95, 5)
    }
    df = pd.DataFrame(data)
    
    df['Nilai_Akhir'] = (df['Nilai_Tugas'] * 0.4) + (df['Nilai_Ujian'] * 0.6)
    rata_rata = df['Nilai_Akhir'].mean()
    mhs_tertinggi = df.loc[df['Nilai_Akhir'].idxmax(), 'ID_Mahasiswa']
    
    html = f"""
    <html>
    <head>
        <title>Analisis Data Praktikum</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f4f6f9; }}
            table {{ border-collapse: collapse; width: 50%; margin-bottom: 20px; background: white; }}
            th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
            th {{ background-color: #28a745; color: white; }}
        </style>
    </head>
    <body>
        <h1>Dashboard Analisis Data Nilai Praktikum</h1>
        <table>
            <tr><th>ID Mahasiswa</th><th>Nilai Tugas</th><th>Nilai Ujian</th><th>Nilai Akhir</th></tr>
    """
    for _, row in df.iterrows():
        html += f"<tr><td>{row['ID_Mahasiswa']}</td><td>{row['Nilai_Tugas']}</td><td>{row['Nilai_Ujian']}</td><td>{row['Nilai_Akhir']:.2f}</td></tr>"
        
    html += f"""
        </table>
        <div>
            <h3>Insight Hasil Analisis:</h3>
            <p>Rata-rata Nilai Akhir Kelas: <b>{rata_rata:.2f}</b></p>
            <p>Mahasiswa dengan Skor Tertinggi: <b>{mhs_tertinggi}</b></p>
        </div>
    </body>
    </html>
    """
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
