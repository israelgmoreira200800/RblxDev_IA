# RblxDev IA

Workspace de desenvolvimento Roblox com fluxos para combate, movimentação, animação, VFX, modelagem, testes no Studio e memória de feedback por projeto. Inclui 62 skills, 29 agentes, guias de qualidade e referências visuais. Os exemplos de RELICS são um perfil específico; escolha o jogo correto antes de editar uma experiência.

## Começar

1. Clone o repositório e abra esta pasta no seu assistente de código.
2. Leia [`AI_INSTRUCTIONS.md`](AI_INSTRUCTIONS.md) e [`START_HERE.md`](START_HERE.md). O Codex usa [`AGENTS.md`](AGENTS.md); Claude usa [`CLAUDE.md`](CLAUDE.md); Gemini pode ler [`GEMINI.md`](GEMINI.md).
3. Antes de trabalhar numa habilidade, consulte o feedback do jogo:

   ```powershell
   python scripts/visual-memory.py search --project RELICS --domain vfx
   ```

4. Registre o feedback após a avaliação, seguindo [`memory/README.md`](memory/README.md).

O utilitário usa apenas a biblioteca padrão do Python. A memória é um histórico consultável compartilhado entre IAs; ela não altera os pesos dos modelos. Para iniciar o Claude CLI no Windows, use `start-claude.ps1` se a ferramenta estiver instalada. Antes de modificar um jogo, confirme a instância e o lugar aberto no Roblox Studio. Não publique uma experiência sem a autorização do responsável.
