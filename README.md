# RblxDev IA (ClaudeBoss)

Workspace de desenvolvimento Roblox com guias de combate, movimentação, animação, VFX, modelagem, testes no Studio e memória de feedback. Contém 62 skills, 29 agentes e referências visuais. O perfil de RELICS é apenas um exemplo: identifique o jogo correto antes de editar qualquer experiência.

## 1. Baixe e confira o projeto

Instale [Git](https://git-scm.com/downloads/win) e [Python](https://www.python.org/downloads/) se ainda não os tiver. No PowerShell, escolha uma pasta sua e execute:

```powershell
git clone https://github.com/israelgmoreira200800/RblxDev_IA.git
Set-Location .\RblxDev_IA
python scripts/visual-memory.py validate
```

O último comando deve mostrar `OK: 5 registros válidos`. Se `python` não for reconhecido no Windows, tente `py scripts/visual-memory.py validate`. Abra **a pasta clonada**, onde estão `README.md`, `CLAUDE.md`, `AGENTS.md` e `GEMINI.md`, como projeto da IA. Não é preciso executar `install-to-claudeboss.ps1` nem `restore-to-folder.ps1` para usar o clone; esses scripts serviam para copiar o projeto para uma pasta antiga específica.

## 2. Escolha a IA

### Claude Code ou Claude Desktop

- **Claude Desktop:** entre na aba **Code**, escolha uma sessão **Local** e selecione a pasta `RblxDev_IA` clonada.
- **Claude Code no terminal:** [instale o Claude Code](https://code.claude.com/docs/en/overview) se necessário. Abra o PowerShell na pasta clonada e rode `claude`. Faça login quando solicitado. `start-claude.ps1` também inicia o comando `claude`, mas não é necessário.
- O Claude Code lê o `CLAUDE.md` do projeto. Os fluxos especializados ficam em `.claude/skills/` e os agentes em `.claude/agents/`. Peça a skill relevante pelo nome, por exemplo `roblox-premium-action-production`, e peça que consulte `roblox-visual-memory` antes de criar um efeito. A conexão do Roblox Studio usada no computador original é uma configuração da instalação do Claude; **o repositório não instala nem conecta o plugin MCP automaticamente**.

### Codex

- No aplicativo Codex/ChatGPT, abra a pasta local `RblxDev_IA` como projeto de código. Se usar o [Codex CLI](https://developers.openai.com/codex), inicie o Codex dentro dessa pasta.
- O Codex reconhece `AGENTS.md`, que aponta para `AI_INSTRUCTIONS.md` e para a memória. Peça: **“Leia `AI_INSTRUCTIONS.md`, consulte a memória de RELICS e use o guia de VFX relevante em `.claude/skills/` antes de propor a habilidade.”**
- Os arquivos em `.claude/skills/` foram criados para o Claude. O Codex pode **ler e aplicar** o conteúdo deles, mas não os carrega automaticamente como skills próprias. Configure uma conexão com o Studio separadamente se quiser que ele inspecione ou altere o jogo diretamente.

### Gemini CLI

- Instale [Node.js 20+](https://nodejs.org/en/download) e depois o [Gemini CLI](https://geminicli.com/docs/get-started/installation/): `npm install -g @google/gemini-cli`.
- No PowerShell, entre na pasta clonada e rode `gemini`. Faça login com sua conta Google quando solicitado. Use `/memory show` para conferir que `GEMINI.md` entrou no contexto; após editar esse arquivo, use `/memory reload`.
- Peça: **“Leia `AI_INSTRUCTIONS.md`, consulte `memory/lessons.jsonl` para RELICS e leia as skills relevantes em `.claude/skills/` antes de trabalhar.”** O Gemini CLI carrega `GEMINI.md` como contexto do projeto, mas as skills e os agentes da pasta `.claude/` não viram recursos nativos do Gemini automaticamente. A integração com Roblox Studio deve ser configurada para o Gemini separadamente.

## 3. Use a memória compartilhada

Todas as IAs usam o mesmo arquivo `memory/lessons.jsonl`. Antes de criar uma habilidade, consulte o jogo e a área:

```powershell
python scripts/visual-memory.py search --project RELICS --domain vfx
python scripts/visual-memory.py search --project RELICS --query "corte sombra"
```

Depois de avaliar o resultado, peça à IA para registrar seu feedback com `python scripts/visual-memory.py add ...`. O formato, os vereditos (`approved`, `rejected`, `needs-work`, `preference`) e um exemplo completo estão em [`memory/README.md`](memory/README.md). Só uma aprovação explícita sua deve ser marcada como `approved`. As regras comuns estão em [`AI_INSTRUCTIONS.md`](AI_INSTRUCTIONS.md).

**Teste inicial para qualquer uma das três IAs:** “Qual é o feedback salvo para o ataque Z de RELICS? Consulte a memória do projeto, mostre a fonte e não edite o jogo.” A resposta deve encontrar o registro aprovado do Z. Depois peça uma habilidade pequena; ela deve identificar o jogo, inspecionar o projeto e propor testes antes de modificar o Studio.

## Roblox Studio e limites

Mantenha o Roblox Studio aberto no lugar correto. Cada IA precisa de uma integração com Studio compatível e autorizada na **sua própria instalação** para ler ou modificar o DataModel; clonar este repositório só fornece instruções, scripts e referências. Sem integração, a IA ainda pode analisar arquivos, planejar e escrever código, mas não deve afirmar que testou algo no Studio. Os caminhos locais de RELICS em `CLAUDE.md` e nos scripts antigos refletem a máquina em que o projeto foi criado: confirme ou adapte esses caminhos se usar outro computador. Não publique uma experiência nem faça upload de assets sem a autorização correspondente.

Para atualizar o clone depois: `git pull`. Se registrar novas lições e quiser compartilhá-las entre computadores ou IAs, salve e envie as alterações de `memory/lessons.jsonl` ao repositório. Essa memória é um histórico consultável, não um treinamento automático dos pesos de Claude, Codex ou Gemini.
