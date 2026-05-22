# Contribuindo para o Purple Team Simulator 💜

Antes de mais nada, muito obrigada por considerar contribuir com o Purple Team Simulator! São pessoas como você que fazem da comunidade de código aberto e cibersegurança um lugar incrível para aprender, inspirar e construir ferramentas robustas.

Este projeto tem como objetivo diminuir a distância entre a segurança ofensiva (Red Team) e defensiva (Blue Team) através de simulação, validação de regras SIEM e forense digital. Não importa se você está começando agora na área ou se já é um profissional sênior: suas contribuições são muito bem-vindas!

## Como posso contribuir?

### 1. Reportando Bugs 🐛
Se você encontrar algum erro na simulação, na extração de evidências (hash) ou na interface, por favor, abra uma **Issue**. 
* Use um título claro e descritivo.
* Descreva o passo a passo exato para reproduzir o problema.
* Inclua prints de tela ou saídas do terminal, se possível.

### 2. Sugerindo Melhorias 💡
Teve uma ideia para um novo vetor de ataque do MITRE ATT&CK? Uma regra de validação SIEM mais eficiente? Ou uma melhoria na cadeia de custódia? 
* Abra uma **Issue** com a tag `enhancement` (melhoria).
* Explique por que essa funcionalidade seria útil e como ela se alinha com a mentalidade Purple Team.

### 3. Pull Requests (Contribuições de Código) 💻
Nós adoramos Pull Requests! Para enviar seu código:
1. Faça um **Fork** do repositório e clone-o na sua máquina local.
2. Crie uma nova branch para a sua funcionalidade ou correção (`git checkout -b feature/NovoAtaqueIncrivel`).
3. Escreva o seu código. Certifique-se de que ele esteja limpo, bem comentado e siga a estrutura existente.
4. Faça o commit das suas alterações com mensagens descritivas (`git commit -m 'Adiciona novo script de execução MITRE T1059'`).
5. Faça o push para a sua branch (`git push origin feature/NovoAtaqueIncrivel`).
6. Abra um **Pull Request** apontando para a branch `main`.

## Configurando o Ambiente de Desenvolvimento
*(Para testar o projeto localmente, siga os passos abaixo:)*
1. Clone o repositório: `git clone https://github.com/suares13/PurpleTeam_Simulator.git`
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute a aplicação: `python app.py` (ou o comando específico de execução)

## Código de Conduta
Ao participar deste projeto, você concorda em manter um ambiente respeitoso, inclusivo e livre de assédio para todos. Construímos ferramentas para educação e defesa. **Não utilize** este simulador ou seus módulos para atividades maliciosas ou não autorizadas.

Muito obrigada por ajudar a construir um ecossistema de cibersegurança melhor e mais integrado! 🛡️
