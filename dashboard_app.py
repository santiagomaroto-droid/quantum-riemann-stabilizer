# -*- coding: utf-8 -*-
"""
Autonomous Researcher System (ARS) - Live Simulation API Server
Servidor ligero que calcula la ecuación de Schrödinger en tiempo real y sirve el dashboard científico.
"""

import os
import sys
import json
import urllib.parse
from http.server import SimpleHTTPRequestHandler, HTTPServer
import numpy as np
import scipy.linalg as la

# Solucionador en tiempo real optimizado (rejilla ligeramente menor para respuestas en <5ms)
class RealTimeSchrodingerSolver:
    def __init__(self, grid_points=160):
        self.N = grid_points
        self.x_min = 0.1
        self.x_max = 8.0
        self.x = np.linspace(self.x_min, self.x_max, self.N)
        self.dx = self.x[1] - self.x[0]

    def solve(self, params):
        c0, c1, c2, c3 = params
        
        # Operador Energía Cinética T (diferencias finitas)
        diag = 2.0 / (self.dx ** 2) * np.ones(self.N)
        offdiag = -1.0 / (self.dx ** 2) * np.ones(self.N - 1)
        T = np.diag(diag) + np.diag(offdiag, k=1) + np.diag(offdiag, k=-1)
        
        # Energía Potencial V
        V_val = c0 * np.log(self.x) + c1 * self.x + c2 * (self.x ** 2) + c3 / self.x
        V = np.diag(V_val)
        
        # Hamiltoniano Completo H = T + V
        H = T + V
        eigenvalues, wavefunctions = la.eigh(H)
        
        return eigenvalues[:10], wavefunctions[:, :10], V_val

solver = RealTimeSchrodingerSolver()

class DashboardAPIHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        if parsed_url.path == '/solve':
            # Interceptar solicitudes del API de resolución física
            query_params = urllib.parse.parse_qs(parsed_url.query)
            try:
                c0 = float(query_params.get('c0', [4.0])[0])
                c1 = float(query_params.get('c1', [1.2])[0])
                c2 = float(query_params.get('c2', [0.05])[0])
                c3 = float(query_params.get('c3', [0.8])[0])
                
                params = [c0, c1, c2, c3]
                eigenvalues, wavefunctions, V_val = solver.solve(params)
                
                response_data = {
                    "x": list(solver.x),
                    "potential": list(V_val),
                    "eigenvalues": list(eigenvalues),
                    "wavefunctions": [list(wavefunctions[:, i]) for i in range(4)]
                }
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(response_data).encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode('utf-8'))
        else:
            # Comportamiento estándar de servidor de archivos estáticos
            super().do_GET()

def run_server(port=8080):
    # Asegurar que el servidor se ejecuta en el directorio base correcto
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)
    
    server_address = ('', port)
    httpd = HTTPServer(server_address, DashboardAPIHandler)
    print(f"\n====================================================================")
    print(f"   ARS LIVE SIMULATION SERVER ACTIVO Y SERVIDO EN EL PUERTO {port}  ")
    print(f"====================================================================")
    print(f"[+] Sirviendo el Dashboard científico en: http://localhost:{port}/model_playground.html")
    print(f"[+] API de resolución cuántica servida en: http://localhost:{port}/solve")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[!] Deteniendo el servidor de simulación ARS...")
        sys.exit(0)

if __name__ == "__main__":
    port_to_use = 8080
    if len(sys.argv) > 1:
        try:
            port_to_use = int(sys.argv[1])
        except ValueError:
            pass
    run_server(port=port_to_use)
