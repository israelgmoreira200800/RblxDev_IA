# Inspeções estruturais no Studio

Inspeção em Edit, somente leitura. Não é teste de comportamento, compatibilidade, propriedade ou desempenho. Confirme a instância pelo nome e arquivo a cada nova sessão; IDs de conexão mudam. Nenhum place de referência foi alterado ou publicado.

## RELICS_VisualSlice.rbxl

- Place local aberto em Edit. Foram contados 11 scripts em ServerScriptService, 60 em ReplicatedStorage, 2 em StarterPlayer e 115 em ServerStorage.
- `ServerScriptService.Relics` contém código e pastas sem outros tipos de descendente, candidato inicial para Script Sync após backup. `ReplicatedStorage.Relics.Shared` combina 23 scripts com 26.465 outras instâncias; não sincronizar esse ramo inteiro.
- Consulte `source/SCRIPT_SYNC_PLAN.md`. O combate não foi modificado nem testado nesta montagem do pacote.

## Advanced R15 Movement System.rbxl

- Place local aberto em Edit. `ReplicatedStorage.MovementSystem` contém 25 objetos Animation, 196 ModuleScripts, 3 Scripts, 20 ParticleEmitters e 6 Trails. `ServerScriptService.MovementSystem` contém 1 Script e 5 ModuleScripts.
- As 25 animações estão em `ReplicatedStorage.MovementSystem.Animations`: Boost 1/2/3, Climb Down/Idle/Left/Right/Up, Dash 1/2/3, Double Jump, Fall, Jump, Land, Run, Slide, Slide Jump, Slide Start/Stop, Wall Jump Left/Right, Wall Mantle / Vault e Wall Run Left/Right.
- O inventário de caminhos e IDs está em `r15-reference-animations.csv`.
- IDs estão definidos nos objetos Animation do place de referência. A existência desses IDs não comprova permissão de uso na experiência RELICS. Inspecionar rig, KeyframeSequence, marcadores, prioridades e transições antes de qualquer aproveitamento. Não copiar o sistema completo de movimento.

## efeitos visuais (placeId 133003513101003)

- Outro Studio aberto em Edit, persistido na nuvem. `Workspace["100+ Combat VFX Pack"]` contém aproximadamente 2.073 ParticleEmitters, 27 Beams e 11 Trails. Há muitos filhos chamados `VFXTemplate`; registrar índice e caminho de cada item escolhido antes de duplicar.
- Os números são contagem de uma vitrine inteira, não orçamento recomendado. A origem, licenças, texturas e permissão de assets ainda precisam de verificação. Nada foi copiado ao RELICS.

## place 16717535224 Mostrurio de VFX.rbxl

- Place local aberto em Edit. Workspace contém aproximadamente 128.332 descendentes, incluindo 3.856 ParticleEmitters, 984 Beams, 36 Trails e 690 scripts de diferentes tipos. Não executar a vitrine como fonte confiável sem revisar o código.
- Sete candidatos com caminhos e contagens estão em `vfx-showcase-candidates.csv`. `Workspace.Fireball` tem 15 emitters e 4 Trails; `Workspace.Crystaline Quark` tem 11 emitters e 96 Beams; `Workspace.Zenith` tem 68 emitters, 110 Beams, 3 Scripts e 4.258 descendentes. `Workspace.impact vfx` tem 3 emitters e 1 Script.
- Os IDs de texturas encontrados nos objetos não garantem permissão na experiência RELICS. Selecionar componentes individuais somente após revisão de código, dependências, licença, teste visual e medição em dispositivo.

## Pendências de inspeção

- `uniusvfx.rbxl`, `Advanced Dynamic Movement System V4.1 (1).rbxl`, `Campos de Treinamento.rbxl` e `rickdev.rbxl`: somente inventário dos arquivos locais, sem abertura nesta sessão.
- Uma captura visual para cada efeito selecionado, demonstração em Play, licença/permissão e perfil de custo continuam pendentes. Marcar qualquer sugestão como referência até essas verificações.
