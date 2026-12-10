---
name: vfx-referencia-premium
description: Criar VFX Roblox de qualidade premium usando como referência visual os places "Mostrurio de VFX" e "uniusvfx" abertos no Roblox Studio (Fireball, Crystaline Quark, Zenith, explosion vfx, test 2, bow m1 vfx, yeniko). Use ao criar, recriar, estudar ou polir efeitos (projéteis, explosões, feixes, auras, hits de arco), quando o usuário citar esses modelos ou pedir VFX "nível vitrine/premium".
---

# VFX com referência premium

Os dois places abertos no Studio são **bibliotecas de referência**, não jogos. Estude como os efeitos são construídos e crie efeitos **novos e adaptados** no projeto de destino.

## Regras fixas

- **Não executar os jogos de referência** (sem Play/Run neles). Inspecione só no DataModel `Edit`, com leitura.
- **Não modificar nem salvar** os places de referência. Toda criação acontece no place de destino (confirme qual é com o usuário se houver dúvida).
- **Não copiar efeitos inteiros.** Pode reaproveitar *técnicas* (estrutura de camadas, faixas de valores, formas de curva) e, quando o acesso permitir, texturas individuais — mas o efeito final precisa de adaptação real: cores, escala, timing, quantidade de camadas e acionamento próprios.
- **Scripts de servidor dessas cópias estão ausentes ou quebrados.** Não dependa deles nem os copie; escreva o acionamento do zero (ver "Acionamento").
- Antes de importar qualquer coisa de fora, aplique a skill `roblox-creator-store-security-audit`.

## Onde estão as referências

Use `list_roblox_studios` para obter os `studio_id` (os ids mudam a cada sessão; identifique pelo nome do arquivo).

**place 16717535224 Mostrurio de VFX.rbxl**
- `Workspace.Fireball` (Model) — 15 ParticleEmitters, 4 Trails, 2 Attachments: projétil com núcleo + rastro.
- `Workspace.Crystaline Quark` (Model) — 96 Beams, 55 Attachments, 11 emitters: efeito majoritariamente de Beams (cristais/raios).
- `Workspace.Zenith` (Model) — 110 Beams, 92 Attachments, 68 emitters, 1 Sound, 3 Scripts, `AnimSaves.Zenith` (KeyframeSequence): habilidade grande e coreografada. Também `Workspace.zenithanim`.
- `Workspace.explosion vfx` (Model > Part) — 10 emitters em 1 Attachment + 1 Script: explosão compacta, boa para estudar burst.
- Extra: `Workspace.goldiepackv3.meshvfx.FireBall` (MeshPart) para técnica de mesh VFX.

**place 91622488851967 uniusvfx.rbxl**
- `Workspace.Folder.test 2` (Part) — 44 emitters em 2 Attachments: muitas camadas num ponto só.
- `Workspace.Folder.bow m1 vfx` (Part) — 82 emitters em 11 Attachments: hit/disparo de arco com várias origens.
- `Workspace.yeniko` (Folder) — ~1382 emitters, 432 Beams, 9 Trails, 848 Attachments; filhos: 3× `rika beam velo olcak` (com `s.Start.fireball`), `x` (Model), 6× `lugi` (Part). Pacote grande: estude um subefeito por vez.

Se algum caminho não existir mais, procure por nome com `game:GetDescendants()` antes de concluir que sumiu.

## Fluxo de trabalho

### 1. Inspecionar (somente leitura)
Use `execute_luau` (datamodel `Edit`) no studio de referência. Primeiro um inventário por modelo, depois o detalhe do emissor/beam que interessa. Exemplo de dump de um emissor:

```lua
local function seq(s)
  local t = {}
  for _, k in ipairs(s.Keypoints) do
    table.insert(t, string.format("%.2f:%.2f", k.Time, k.Value))
  end
  return table.concat(t, " ")
end
local root = workspace:FindFirstChild("Fireball")
local out = {}
for _, d in ipairs(root:GetDescendants()) do
  if d:IsA("ParticleEmitter") then
    table.insert(out, string.format(
      "%s | tex=%s | rate=%g life=%s-%s speed=%s-%s | size[%s] | transp[%s] | light=%g/%g | zoff=%g | orient=%s | flip=%s | emitCount=%s emitDelay=%s",
      d:GetFullName(), d.Texture, d.Rate, d.Lifetime.Min, d.Lifetime.Max,
      d.Speed.Min, d.Speed.Max, seq(d.Size), seq(d.Transparency),
      d.LightEmission, d.LightInfluence, d.ZOffset, tostring(d.Orientation),
      tostring(d.FlipbookLayout),
      tostring(d:GetAttribute("EmitCount")), tostring(d:GetAttribute("EmitDelay"))))
  end
end
return table.concat(out, "\n")
```

Registre, para cada camada relevante:
- **Attachments**: posição/orientação relativas, hierarquia (quem é origem/destino de Beams).
- **ParticleEmitters**: Texture, Color (ColorSequence), Size e Transparency (NumberSequence — anote todos os keypoints e envelopes), Lifetime, Speed, SpreadAngle, Rotation/RotSpeed, Drag, Acceleration, LightEmission/LightInfluence, Brightness, ZOffset, Orientation, Squash, FlipbookLayout/Mode/Framerate, LockedToPart, Rate vs. Emit por atributo (`EmitCount`, `EmitDelay`, `EmitDuration` são convenções comuns nesses packs).
- **Beams**: Attachment0/1, Texture, TextureMode/Length/Speed, CurveSize0/1, Width0/1, Segments, FaceCamera, Color/Transparency.
- **Trails**: Lifetime, MinLength, WidthScale, Transparency, Texture, FaceCamera.
- **Texturas**: liste os `rbxassetid` únicos; anote formato (flipbook, gradiente, estrela, anel, fumaça).
- **Scripts presentes**: leia com `script_read` só para entender a intenção de timing; não reutilize.

Use `screen_capture` do viewport em Edit (focando o modelo) para ver o visual; não entre em Play.

### 2. Analisar
Transforme o dump em uma ficha curta: quantas camadas, papel de cada uma (núcleo, brilho, faíscas, fumaça, anel/shockwave, distorção, detritos), paleta, duração total, e as **formas de curva** recorrentes (ex.: Size cresce rápido e cai; Transparency 1→0 em 5% e volta a 1 no fim). Isso é o que se reaproveita — não as instâncias.

### 3. Criar o VFX novo
Monte no place de destino, dentro de um template em `ReplicatedStorage` (ex.: `ReplicatedStorage.VFX.<NomeDoEfeito>`), com camadas organizadas por fase:

- **Entrada (antecipação, 0–15% do tempo)**: flash curto, anel contraindo ou partículas convergindo; Size pequeno → médio, Transparency 1 → 0 rápido.
- **Pico (impacto)**: núcleo brilhante (LightEmission alto), burst de faíscas com Speed alta e Drag, shockwave (anel com Size crescendo), luz (PointLight tweenada), camera shake leve opcional.
- **Fade (sustentação e saída)**: fumaça/brasas com Lifetime maior, Transparency subindo até 1, Size continuando a crescer devagar; nada some de uma vez.

Diretrizes:
- 4–8 camadas costumam bastar; mais que isso precisa justificativa visual.
- Varie cor e escala em relação à referência para que o resultado seja do projeto, não um clone.
- Use envelopes nas NumberSequences para variação natural.
- Prefira `Emit(n)` com atributos por camada a `Rate` contínuo para efeitos pontuais.

### 4. Implementar o acionamento (sempre próprio)
- Módulo cliente `VFXPlayer` (em `ReplicatedStorage`) que clona o template, posiciona, lê atributos (`EmitCount`, `EmitDelay`, `EmitDuration`) e chama `Emit`/liga `Enabled` por camada, liga Beams/Trails e limpa com `Debris`/`task.delay` após a maior Lifetime.
- O servidor valida a ação (cooldown, alcance, dono) e dispara um `RemoteEvent` para os clientes com posição/CFrame; os clientes renderizam. O servidor nunca cria centenas de partículas.
- Projéteis: movimento visual no cliente; colisão/dano decididos no servidor.
- Siga `roblox-dev:roblox-security` para validação do remote.

### 5. Verificar
- **Acesso aos assets**: para cada textura/som usado, confirme que carrega no place de destino (ex.: `ContentProvider:PreloadAsync` com callback de status, ou checar visualmente). Asset de terceiros sem permissão aparece em branco/quadrado — troque por textura própria (gere com `generate_texture`/`upload_image`) ou peça ao usuário uma alternativa.
- **Desempenho**: conte partículas vivas no pico, Beams com muitos Segments, emissores com Rate alto e LightEmission sobreposto. Metas práticas: efeito comum < ~300 partículas simultâneas; nada de emissor contínuo esquecido ligado; instâncias destruídas após o fim. Para efeitos repetidos, use pooling. Consulte `roblox-performance-optimization` se houver dúvida.
- **Teste visual**: no place de destino (não nos de referência), rode o efeito, capture com `screen_capture`/`video_capture` e compare a sensação com a referência — entrada, pico e fade devem ser legíveis.
- Verifique o console (`get_console_output`) sem erros.

## Entrega
Diga ao usuário: qual referência inspirou o quê, o que foi adaptado, onde ficou o template e o módulo, resultado do teste de assets e números de desempenho medidos. Se algo não foi verificado, diga.
