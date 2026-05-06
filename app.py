from flask import Flask, render_template, request, jsonify
import hashlib
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/validar_regra', methods=['POST'])
def validar_regra():
    dados = request.json
    regra = dados.get('regra', '').lower()
    tech_id = dados.get('tech_id', '')
    
    # Dicionário de validação inteligente (O "Cérebro" do SIEM)
    keywords_obrigatorias = {
        "T1566.001": ["pdf", "macro", "attachment", "file", "extension"],
        "T1078": ["login", "location", "geo", "time", "hora", "country"],
        "T1059.001": ["powershell", "encodedcommand", "bypass", "execution", "cmd"],
        "T1486": ["rename", "mass", "extension", "file", "arquivo", "count"],
        "T1595": ["port", "scan", "ip", "connection", "porta"]
    }
    
    if tech_id in keywords_obrigatorias:
        palavras_esperadas = keywords_obrigatorias[tech_id]
        
        # Confere se o jogador usou pelo menos uma palavra técnica coerente com o ataque
        if any(palavra in regra for palavra in palavras_esperadas):
            return jsonify({"status": "ok"})
        else:
            return jsonify({
                "status": "erro", 
                "mensagem": "Regra muito genérica. Faltam parâmetros técnicos cruciais para bloquear esta ameaça específica."
            })
            
    return jsonify({"status": "erro", "mensagem": "Técnica não reconhecida pelo sistema."})

@app.route('/gerar_relatorio', methods=['POST'])
def gerar_relatorio():
    dados = request.json
    logs = dados.get('logs', [])
    
    # Monta o texto do relatório forense
    relatorio = "=== RELATÓRIO FORENSE - PURPLE TEAM SIM ===\n"
    relatorio += f"Data da extração: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    relatorio += "-" * 60 + "\n"
    
    for item in logs:
        relatorio += f"[{item['time']}] {item['msg']}\n"
        
    relatorio += "-" * 60 + "\n"
    relatorio += "FIM DA EVIDÊNCIA\n"
    
    # Calcula o Hash SHA-256 para garantir a integridade da Cadeia de Custódia
    hash_evidencia = hashlib.sha256(relatorio.encode('utf-8')).hexdigest()
    
    return jsonify({
        "relatorio_texto": relatorio,
        "hash_sha256": hash_evidencia
    })

if __name__ == '__main__':
    app.run(debug=True)