# Pesquisa de skills e agentes

Pesquisa em 10 de dezembro de 2026. A lista abaixo registra fontes para consulta. Os 12 novos skills e 8 agentes do pacote são definições originais para o RELICS; não são cópias desses repositórios. Não foram executados instaladores externos, hooks ou servidores MCP.

| Fonte | Recursos interessantes | Decisão |
| --- | --- | --- |
| [Anthropic Skills](https://github.com/anthropics/skills) | Formato oficial de SKILL.md, marketplace e exemplos | Referência de formato; não instalar plugins de documentos sem demanda |
| [RoDesignerAI Roblox Skills](https://github.com/RoDesignerAI/roblox-skills) | Fluxo de desenvolvimento e atualizações da engine | Consultar antes de importar; parte do tema já está coberta |
| [SyphoDev Roblox AI Skills](https://github.com/SyphoDev-yt/roblox-ai-skills) | UI, mapas, modelos, VFX, SFX, animação e agentes | Boa fonte de ideias; licença própria e scripts de setup exigem revisão |
| [Roblox Studio Plugin](https://github.com/ritvarsbiksis/roblox-studio-plugin) | Studio MCP, revisão de publicação, otimização Blender e keyframes | Não instalar ponte adicional sem necessidade; Studio MCP existente já conecta |
| [Blender Agent Skills](https://github.com/EL4CTEO/blender-skills) | 28 fluxos de UV, bake, rig, exportação e QA | Potencial para uso seletivo; verificar versão do Blender antes |
| [Roblox Dev Kit](https://github.com/WojciechJelen/roblox-dev-kit) | Rojo, Rokit, Luau tipado e verificação de ambiente | Avaliar em projeto novo; não migrar o place atual automaticamente |
| [Robloxmaxxing](https://github.com/aaksa/robloxmaxxing) | Blender para assets Roblox com prévia e importação | Sobreposição com pipeline local; avaliar scripts e upload |
| [Awesome Coding Agent Skills](https://github.com/Abdalkaderdev/awesome-coding-agent-skills) | Índice amplo de skills e subagentes | Descoberta; cada candidato deve ser auditado individualmente |
| [Awesome Claude Code Subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) | Papéis gerais de engenharia | Curadoria, não copiar dezenas de papéis redundantes |
| [Anthropic Claude Code Docs](https://code.claude.com/docs/en/how-claude-code-works) | Como o Claude carrega skills e delega agentes | Referência de funcionamento |

## Critérios para futura importação

1. Resolver lacuna real que não esteja coberta pelos 58 skills e 27 agentes locais.
2. Examinar licença, versão/commit, scripts, hooks, dependências, acesso à rede e credenciais.
3. Preferir instalação local ao projeto. Não instalar outro Studio MCP sobre a conexão existente sem teste isolado.
4. Validar nome, frontmatter, links, execução e compatibilidade; registrar origem e mudanças.
5. Testar no place local com backup e nunca publicar RELICS sem pedido explícito.

Fontes técnicas oficiais: [Roblox Script Sync](https://create.roblox.com/docs/scripting/sync), [Avatar Settings](https://create.roblox.com/docs/studio/avatar-settings), [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [desempenho](https://create.roblox.com/docs/performance-optimization/improve).
