# -*- coding: utf-8 -*-
"""
Autonomous Researcher System (ARS) - Graph Engine
Módulo para el modelado y visualización del Grafo de Conocimiento Científico.
"""

import json
import os
import datetime

class ScientificKnowledgeGraph:
    def __init__(self):
        self.nodes = {}
        self.edges = []
        self.init_default_graph()

    def add_node(self, node_id, label, node_type, description="", metadata=None):
        """Añade o actualiza un nodo en el grafo."""
        self.nodes[node_id] = {
            "id": node_id,
            "label": label,
            "type": node_type,  # 'Theory', 'Concept', 'Simulation', 'Optimization', 'Result'
            "description": description,
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "metadata": metadata or {}
        }

    def add_edge(self, source, target, relation, weight=1.0):
        """Añade una relación dirigida entre dos nodos."""
        # Verificar que ambos nodos existan
        if source not in self.nodes:
            self.add_node(source, source.replace("_", " ").title(), "Concept")
        if target not in self.nodes:
            self.add_node(target, target.replace("_", " ").title(), "Concept")
        
        # Evitar duplicados exactos
        for edge in self.edges:
            if edge["source"] == source and edge["target"] == target and edge["relation"] == relation:
                return
                
        self.edges.append({
            "source": source,
            "target": target,
            "relation": relation,
            "weight": weight
        })

    def init_default_graph(self):
        """Inicializa los conceptos fundamentales de la investigación de Hilbert-Pólya."""
        self.add_node(
            "riemann_hypothesis", 
            "Hipótesis de Riemann", 
            "Concept", 
            "El problema abierto más importante en teoría de números. Afirma que todos los ceros no triviales de la función zeta están en Re(s) = 1/2."
        )
        self.add_node(
            "hilbert_polya_conjecture", 
            "Conjetura de Hilbert-Pólya", 
            "Theory", 
            "Hipótesis física que sugiere que los ceros de Riemann corresponden a los autovalores de un operador autoadjunto cuántico H."
        )
        self.add_node(
            "berry_keating_hamiltonian", 
            "Hamiltoniano de Berry-Keating", 
            "Theory", 
            "Modelo cuántico clásico H = (xp + px)/2 propuesto para representar espectralmente los ceros de Riemann. Inestable clásica y cuánticamente."
        )
        self.add_node(
            "quantum_spectral_stabilization", 
            "Estabilización Espectral Cuántica", 
            "Concept", 
            "Concepto que busca confinar o deformar el espacio de fases del Hamiltoniano para estabilizar sus autovalores y aproximar los ceros de Riemann."
        )
        self.add_node(
            "hybrid_optimizer",
            "Algoritmo Híbrido Global-Local",
            "Optimization",
            "Algoritmo que acopla Differential Evolution para una búsqueda global estocástica y Nelder-Mead para una sintonía fina local de alta precisión."
        )
        self.add_node(
            "vqe_ansatz",
            "Ansatz del Circuito Cuántico VQE",
            "Theory",
            "Ansatz variacional cuántico de 2 cúbits usando compuertas de rotación Ry de Pauli para simular el Hamiltoniano en computadoras cuánticas NISQ."
        )
        self.add_node(
            "vqe_simulation",
            "Simulación Variacional Cuántica",
            "Simulation",
            "Simulación numérica en NumPy del Variational Quantum Eigensolver (VQE) que converge al autovalor cuántico fundamental del sistema."
        )
        
        self.add_edge("hilbert_polya_conjecture", "riemann_hypothesis", "intenta_probar")
        self.add_edge("berry_keating_hamiltonian", "hilbert_polya_conjecture", "propone_modelo_para")
        self.add_edge("quantum_spectral_stabilization", "berry_keating_hamiltonian", "resuelve_inestabilidad_de")
        self.add_edge("hybrid_optimizer", "quantum_spectral_stabilization", "optimiza_potencial_de")
        self.add_edge("vqe_ansatz", "quantum_spectral_stabilization", "mapea_subespacio_de")
        self.add_edge("vqe_simulation", "vqe_ansatz", "ejecuta_ansatz_de")

    def save_json(self, filepath):
        """Guarda el estado del grafo en un archivo JSON."""
        data = {
            "nodes": list(self.nodes.values()),
            "edges": self.edges
        }
        os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load_json(self, filepath):
        """Carga el estado del grafo desde un archivo JSON."""
        if not os.path.exists(filepath):
            return
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.nodes = {n["id"]: n for n in data.get("nodes", [])}
            self.edges = data.get("edges", [])

    def generate_html_visualization(self, filepath):
        """Generates a state-of-the-art D3.js visualization HTML file."""
        os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
        
        nodes_list = list(self.nodes.values())
        edges_list = self.edges
        
        graph_data_json = json.dumps({
            "nodes": nodes_list,
            "links": edges_list
        }, ensure_ascii=False)

        html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ARS - Grafo de Conocimiento Científico</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Plus+Jakarta+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        :root {{
            --bg-gradient-start: #060913;
            --bg-gradient-end: #020308;
            --card-bg: rgba(15, 23, 42, 0.45);
            --card-border: rgba(255, 255, 255, 0.08);
            
            --color-theory: #00F2FE;
            --color-concept: #BF5AF2;
            --color-simulation: #FF416C;
            --color-optimization: #FFD200;
            --color-result: #00FF87;
            
            --text-primary: #F8FAFC;
            --text-secondary: #94A3B8;
        }}

        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            background: radial-gradient(circle at center, var(--bg-gradient-start) 0%, var(--bg-gradient-end) 100%);
            color: var(--text-primary);
            height: 100vh;
            overflow: hidden;
            display: flex;
        }}

        #app-container {{
            display: flex;
            width: 100%;
            height: 100%;
            position: relative;
        }}

        /* Header Premium overlay */
        header {{
            position: absolute;
            top: 24px;
            left: 24px;
            z-index: 10;
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid var(--card-border);
            padding: 16px 28px;
            border-radius: 16px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            pointer-events: none;
        }}

        header h1 {{
            font-family: 'Outfit', sans-serif;
            font-size: 22px;
            font-weight: 800;
            letter-spacing: 0.5px;
            background: linear-gradient(135deg, #00F2FE 0%, #4FACFE 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 4px;
            text-transform: uppercase;
        }}

        header p {{
            font-size: 11px;
            color: var(--text-secondary);
            font-weight: 400;
            letter-spacing: 1px;
            text-transform: uppercase;
        }}

        /* Canvas for D3 */
        #graph-canvas {{
            flex: 1;
            height: 100%;
            cursor: grab;
        }}

        #graph-canvas:active {{
            cursor: grabbing;
        }}

        /* Glassmorphic Details Card */
        #details-panel {{
            width: 380px;
            background: rgba(10, 15, 30, 0.7);
            backdrop-filter: blur(24px);
            -webkit-backdrop-filter: blur(24px);
            border-left: 1px solid var(--card-border);
            padding: 32px;
            display: flex;
            flex-direction: column;
            gap: 24px;
            box-shadow: -10px 0 40px rgba(0,0,0,0.6);
            z-index: 10;
            overflow-y: auto;
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        }}

        .panel-title {{
            font-family: 'Outfit', sans-serif;
            font-size: 24px;
            font-weight: 700;
            line-height: 1.2;
            color: var(--text-primary);
        }}

        .badge {{
            display: inline-block;
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 10px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            width: fit-content;
        }}

        .badge-theory {{ background: rgba(0, 242, 254, 0.15); color: var(--color-theory); border: 1px solid rgba(0, 242, 254, 0.3); }}
        .badge-concept {{ background: rgba(191, 90, 242, 0.15); color: var(--color-concept); border: 1px solid rgba(191, 90, 242, 0.3); }}
        .badge-simulation {{ background: rgba(255, 65, 108, 0.15); color: var(--color-simulation); border: 1px solid rgba(255, 65, 108, 0.3); }}
        .badge-optimization {{ background: rgba(255, 210, 0, 0.15); color: var(--color-optimization); border: 1px solid rgba(255, 210, 0, 0.3); }}
        .badge-result {{ background: rgba(0, 255, 135, 0.15); color: var(--color-result); border: 1px solid rgba(0, 255, 135, 0.3); }}

        .divider {{
            height: 1px;
            background: linear-gradient(90deg, var(--card-border) 0%, rgba(255,255,255,0) 100%);
        }}

        .section-header {{
            font-size: 12px;
            color: var(--text-secondary);
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 8px;
        }}

        .description-text {{
            font-size: 14px;
            color: #E2E8F0;
            line-height: 1.6;
            font-weight: 300;
        }}

        .metadata-container {{
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            padding: 16px;
            font-size: 12px;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}

        .meta-row {{
            display: flex;
            justify-content: space-between;
        }}

        .meta-label {{
            color: var(--text-secondary);
            font-weight: 600;
        }}

        .meta-value {{
            color: var(--text-primary);
            font-family: monospace;
            font-size: 12px;
        }}

        /* Legend overlay */
        #legend {{
            position: absolute;
            bottom: 24px;
            left: 24px;
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid var(--card-border);
            border-radius: 12px;
            padding: 16px 20px;
            display: flex;
            flex-direction: column;
            gap: 10px;
            z-index: 10;
        }}

        .legend-item {{
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 12px;
            color: var(--text-secondary);
        }}

        .legend-dot {{
            width: 10px;
            height: 10px;
            border-radius: 50%;
        }}

        /* Node aesthetics */
        .node {{
            stroke-width: 2px;
            transition: stroke-width 0.2s;
        }}
        .node:hover {{
            stroke-width: 4px !important;
            filter: drop-shadow(0 0 8px currentColor);
        }}

        .link {{
            stroke: var(--card-border);
            stroke-opacity: 0.6;
            stroke-width: 1.5px;
            fill: none;
            transition: stroke-opacity 0.2s;
        }}

        .link-text {{
            font-size: 9px;
            fill: var(--text-secondary);
            text-anchor: middle;
            font-weight: 600;
            pointer-events: none;
        }}

        /* Interactive controls */
        .controls {{
            position: absolute;
            top: 24px;
            right: 404px;
            display: flex;
            flex-direction: column;
            gap: 8px;
            z-index: 10;
        }}

        .control-btn {{
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid var(--card-border);
            color: var(--text-primary);
            width: 40px;
            height: 40px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            font-size: 18px;
            font-weight: 700;
            box-shadow: 0 4px 12px rgba(0,0,0,0.3);
            transition: all 0.2s;
        }}

        .control-btn:hover {{
            background: rgba(255, 255, 255, 0.1);
            border-color: rgba(255,255,255,0.2);
            transform: translateY(-2px);
        }}

    </style>
</head>
<body>
    <div id="app-container">
        <header>
            <h1>Investigador Autónomo (ARS)</h1>
            <p>Grafo de Relaciones Científicas y Descubrimientos</p>
        </header>

        <div class="controls">
            <div class="control-btn" onclick="zoomIn()">+</div>
            <div class="control-btn" onclick="zoomOut()">−</div>
            <div class="control-btn" onclick="resetZoom()">⟲</div>
        </div>

        <svg id="graph-canvas"></svg>

        <div id="legend">
            <div class="legend-item">
                <div class="legend-dot" style="background: var(--color-theory);"></div>
                <span>Teoría / Modelo</span>
            </div>
            <div class="legend-item">
                <div class="legend-dot" style="background: var(--color-concept);"></div>
                <span>Concepto Científico</span>
            </div>
            <div class="legend-item">
                <div class="legend-dot" style="background: var(--color-simulation);"></div>
                <span>Simulación Cuántica</span>
            </div>
            <div class="legend-item">
                <div class="legend-dot" style="background: var(--color-optimization);"></div>
                <span>Algoritmo de Optimización</span>
            </div>
            <div class="legend-item">
                <div class="legend-dot" style="background: var(--color-result);"></div>
                <span>Resultado Obtenido</span>
            </div>
        </div>

        <div id="details-panel">
            <div style="display: flex; flex-direction: column; gap: 8px;">
                <div id="detail-badge" class="badge badge-theory">Teoría</div>
                <h2 id="detail-title" class="panel-title">Selecciona un nodo</h2>
            </div>
            <div class="divider"></div>
            <div>
                <div class="section-header">Descripción</div>
                <p id="detail-desc" class="description-text">Haz clic en cualquier nodo o relación del grafo para explorar en profundidad las hipótesis cuánticas, las formulaciones matemáticas y las simulaciones del espectro de Riemann.</p>
            </div>
            <div class="divider"></div>
            <div>
                <div class="section-header">Metadatos de Investigación</div>
                <div id="detail-meta" class="metadata-container">
                    <div class="meta-row">
                        <span class="meta-label">Fecha Registro:</span>
                        <span id="meta-date" class="meta-value">-</span>
                    </div>
                    <div class="meta-row">
                        <span class="meta-label">Identificador:</span>
                        <span id="meta-id" class="meta-value">-</span>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const graphData = {graph_data_json};

        // Setup SVG canvas
        const svg = d3.select("#graph-canvas");
        let width = document.getElementById("graph-canvas").clientWidth;
        let height = document.getElementById("graph-canvas").clientHeight;

        window.addEventListener("resize", () => {{
            width = document.getElementById("graph-canvas").clientWidth;
            height = document.getElementById("graph-canvas").clientHeight;
            simulation.force("center", d3.forceCenter(width / 2, height / 2)).alpha(0.3).restart();
        }});

        // Definition of markers for arrowheads
        svg.append("defs").append("marker")
            .attr("id", "arrow")
            .attr("viewBox", "0 -5 10 10")
            .attr("refX", 22)
            .attr("refY", 0)
            .attr("markerWidth", 6)
            .attr("markerHeight", 6)
            .attr("orient", "auto")
            .append("path")
            .attr("d", "M0,-4L10,0L0,4")
            .attr("fill", "rgba(255,255,255,0.15)");

        const gContainer = svg.append("g");

        // Zoom Behavior
        const zoom = d3.zoom()
            .scaleExtent([0.2, 4])
            .on("zoom", (event) => {{
                gContainer.attr("transform", event.transform);
            }});
        
        svg.call(zoom);

        // Colors mapping by node type
        const colorMap = {{
            "Theory": "#00F2FE",
            "Concept": "#BF5AF2",
            "Simulation": "#FF416C",
            "Optimization": "#FFD200",
            "Result": "#00FF87"
        }};

        // D3 Simulation Setup
        const simulation = d3.forceSimulation(graphData.nodes)
            .force("link", d3.forceLink(graphData.links).id(d => d.id).distance(160))
            .force("charge", d3.forceManyBody().strength(-400))
            .force("center", d3.forceCenter(width / 2, height / 2))
            .force("collision", d3.forceCollide().radius(45));

        // Create Links
        const link = gContainer.append("g")
            .attr("class", "links")
            .selectAll("line")
            .data(graphData.links)
            .enter().append("line")
            .attr("class", "link")
            .attr("marker-end", "url(#arrow)");

        // Create Link Labels
        const linkText = gContainer.append("g")
            .attr("class", "link-labels")
            .selectAll("text")
            .data(graphData.links)
            .enter().append("text")
            .attr("class", "link-text")
            .text(d => d.relation);

        // Create Nodes
        const node = gContainer.append("g")
            .attr("class", "nodes")
            .selectAll("circle")
            .data(graphData.nodes)
            .enter().append("circle")
            .attr("class", "node")
            .attr("r", 15)
            .attr("fill", d => colorMap[d.type] || "#ffffff")
            .attr("stroke", d => d3.color(colorMap[d.type] || "#ffffff").darker(0.5))
            .call(d3.drag()
                .on("start", dragstarted)
                .on("drag", dragged)
                .on("end", dragended))
            .on("click", (event, d) => {{
                selectNode(d);
                event.stopPropagation();
            }});

        // Create Node Text Labels
        const labels = gContainer.append("g")
            .attr("class", "labels")
            .selectAll("text")
            .data(graphData.nodes)
            .enter().append("text")
            .attr("font-size", "11px")
            .attr("font-weight", "600")
            .attr("fill", "var(--text-primary)")
            .attr("text-anchor", "middle")
            .attr("dy", -22)
            .attr("pointer-events", "none")
            .text(d => d.label);

        // Simulation Update
        simulation.on("tick", () => {{
            link
                .attr("x1", d => d.source.x)
                .attr("y1", d => d.source.y)
                .attr("x2", d => d.target.x)
                .attr("y2", d => d.target.y);

            linkText
                .attr("x", d => (d.source.x + d.target.x) / 2)
                .attr("y", d => (d.source.y + d.target.y) / 2 - 4);

            node
                .attr("cx", d => d.x)
                .attr("cy", d => d.y);

            labels
                .attr("x", d => d.x)
                .attr("y", d => d.y);
        }});

        // Drag handlers
        function dragstarted(event, d) {{
            if (!event.active) simulation.alphaTarget(0.3).restart();
            d.fx = d.x;
            d.fy = d.y;
        }}

        function dragged(event, d) {{
            d.fx = event.x;
            d.fy = event.y;
        }}

        function dragended(event, d) {{
            if (!event.active) simulation.alphaTarget(0);
            d.fx = null;
            d.fy = null;
        }}

        // Selection details mapping
        function selectNode(d) {{
            const badge = document.getElementById("detail-badge");
            const title = document.getElementById("detail-title");
            const desc = document.getElementById("detail-desc");
            const dateSpan = document.getElementById("meta-date");
            const idSpan = document.getElementById("meta-id");
            const metaContainer = document.getElementById("detail-meta");

            // Update badge type
            badge.className = "badge badge-" + d.type.toLowerCase();
            badge.innerText = d.type === "Theory" ? "Teoría" : 
                            d.type === "Concept" ? "Concepto" : 
                            d.type === "Simulation" ? "Simulación" : 
                            d.type === "Optimization" ? "Optimización" : "Resultado";

            title.innerText = d.label;
            desc.innerText = d.description || "Sin descripción registrada.";
            dateSpan.innerText = d.timestamp || "-";
            idSpan.innerText = d.id;

            // Clear previous custom metadata and re-populate
            const staticRows = Array.from(metaContainer.children).slice(0, 2);
            metaContainer.innerHTML = "";
            staticRows.forEach(row => metaContainer.appendChild(row));

            if (d.metadata && Object.keys(d.metadata).length > 0) {{
                Object.entries(d.metadata).forEach(([key, val]) => {{
                    const row = document.createElement("div");
                    row.className = "meta-row";
                    
                    const lbl = document.createElement("span");
                    lbl.className = "meta-label";
                    lbl.innerText = key.charAt(0).toUpperCase() + key.slice(1) + ":";
                    
                    const v = document.createElement("span");
                    v.className = "meta-value";
                    v.innerText = typeof val === "object" ? JSON.stringify(val) : val;

                    row.appendChild(lbl);
                    row.appendChild(v);
                    metaContainer.appendChild(row);
                }});
            }}

            // Highlight selected node
            node.attr("r", n => n.id === d.id ? 20 : 15)
                .attr("stroke-width", n => n.id === d.id ? 4 : 2);
        }}

        // Click outside node resets detail
        svg.on("click", () => {{
            const badge = document.getElementById("detail-badge");
            const title = document.getElementById("detail-title");
            const desc = document.getElementById("detail-desc");
            const dateSpan = document.getElementById("meta-date");
            const idSpan = document.getElementById("meta-id");
            const metaContainer = document.getElementById("detail-meta");

            badge.className = "badge badge-theory";
            badge.innerText = "Teoría";
            title.innerText = "Selecciona un nodo";
            desc.innerText = "Haz clic en cualquier nodo o relación del grafo para explorar en profundidad las hipótesis cuánticas, las formulaciones matemáticas y las simulaciones del espectro de Riemann.";
            dateSpan.innerText = "-";
            idSpan.innerText = "-";
            
            // Keep only date and id rows
            const staticRows = Array.from(metaContainer.children).slice(0, 2);
            metaContainer.innerHTML = "";
            staticRows.forEach(row => metaContainer.appendChild(row));

            node.attr("r", 15).attr("stroke-width", 2);
        }});

        // Navigation controls
        function zoomIn() {{
            svg.transition().duration(300).call(zoom.scaleBy, 1.3);
        }}

        function zoomOut() {{
            svg.transition().duration(300).call(zoom.scaleBy, 0.7);
        }}

        function resetZoom() {{
            svg.transition().duration(400).call(zoom.transform, d3.zoomIdentity);
        }}
    </script>
</body>
</html>
"""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)

if __name__ == '__main__':
    # Ejecución de prueba rápida
    graph = ScientificKnowledgeGraph()
    graph.save_json("test_graph.json")
    graph.generate_html_visualization("test_graph.html")
    print("Grafo de conocimiento inicializado y guardado de prueba.")
