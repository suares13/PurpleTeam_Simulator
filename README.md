<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&weight=700&size=30&pause=1000&color=4B0082&center=true&vCenter=true&width=600&lines=PURPLE+TEAM+SIMULATOR;Emulacao+de+Ataque+e+Defesa" alt="Typing SVG" />
</p>

<p align="center">
  <img src="./assets/purple-team-sim.gif" alt="PURPLE TEAM SIMULATOR">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/Flask-Web%20Framework-lightgrey.svg" alt="Flask">
  <img src="https://img.shields.io/badge/Frontend-HTML%2FCSS%2FJS-orange.svg" alt="Frontend">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License MIT">
</p>

---

## 📖 Sobre a Origem do Projeto

Este é o **quarto de uma série de projetos** que estou a desenvolver como aplicação prática do curso **CIBERSEGURIDAD APLICADA: REGLAMENTOS, INTELIGENCIA Y DEFENSA**. 

De todos os desafios propostos na formação até agora, **este foi, de longe, o mais complexo, exigente e interessante de construir**. A transição de scripts de terminal para uma arquitetura Full-Stack com validação de segurança em tempo real representou um marco fundamental na minha evolução técnica.

> Este curso é oferecido pelo **CIBERIA**, um projeto coordenado pela **Universidade de Salamanca**, que visa a digitalização e segurança de empresas e organismos públicos na região de Castela e Leão e no centro de Portugal (zona CENCYL).

---

## 🎯 O Porquê deste Projeto (Justificativa)

O conceito de **Purple Team** surge para resolver um problema crítico na cibersegurança: o isolamento entre as equipas de ataque (Red Team) e defesa (Blue Team). Muitas vezes, o Red Team identifica falhas que o Blue Team demora a mitigar por falta de comunicação direta.

Este simulador foi construído para demonstrar como essa colaboração pode ser automatizada e eficiente. Ele força o operador a pensar como um atacante para identificar o "gap" e, imediatamente, agir como um defensor para criar a regra de mitigação que será validada pelo sistema.

### O Salto Técnico (Elementos do Simulador)
Para elevar o nível deste projeto, foram integrados pilares fundamentais da segurança ofensiva e defensiva:
* **Emulação de Adversários:** Implementação de técnicas reais mapeadas pelo framework **MITRE ATT&CK** (como *Spearphishing*, *PowerShell* e *Ransomware*).
* **Validação Inteligente (SIEM/EDR):** O backend em **Python (Flask)** atua como o cérebro do SIEM. Ele não aceita apenas texto; processa a regra enviada via API e utiliza lógica de palavras-chave para garantir que a defesa proposta é tecnicamente eficaz contra o ataque em curso.
* **Integridade e Cadeia de Custódia:** O sistema inclui uma funcionalidade de extração de evidências que utiliza a biblioteca `hashlib` para gerar um **Hash SHA-256**. Isto garante que o relatório de incidentes é íntegro e possui validade forense, provando matematicamente que os dados não foram alterados.

---

## 💻 Demonstração Visual

Abaixo, os detalhes da interface e das funcionalidades do simulador em ação:

<p align="center">
  <img src="./assets/interface.png" width="85%" alt="Interface do Dashboard SOC">
  <br><em>1. Interface principal inspirada em Dashboards de SOC (Security Operations Center).</em>
</p>

<p align="center">
  <img src="./assets/funcionando.png" width="48%" alt="Regra validada no SIEM">
  <img src="./assets/hash.png" width="48%" alt="Cálculo do Hash SHA-256">
</p>
<p align="center">
  <em>2. À esquerda, a validação da regra de mitigação pelo motor Python; à direita, a extração da evidência com o respetivo Hash SHA-256 para a Cadeia de Custódia.</em>
</p>

---

## 🚀 Como Executar Localmente

Este projeto utiliza uma arquitetura cliente-servidor. Siga estes passos para configurar o ambiente:

**1. Clonar o Repositório:**
```bash
git clone [https://github.com/suares13/PurpleTeam_Simulator.git](https://github.com/suares13/PurpleTeam_Simulator.git)
```

**2. Acesse a pasta do projeto:**
   ```bash
   cd PurpleTeam_Simulator
   ```
**3. Instalar Dependências:**
   ```bash
   pip install flask
   ```

**4. Execute a ferramenta:**
   ```bash
   python app.py
   ```

---

## 👩‍💻 Autora

**Victória Santos Suares da Silva**
*Estudante de Engenharia de Software e Pesquisadora em IA Justa e Transparente.*
Foco em Segurança Ofensiva, Análise de Vulnerabilidades e Ciberdireito.

* **LinkedIn:** https://www.linkedin.com/in/victoria-suares/
* **GitHub:** [@suares13](https://github.com/suares13)
