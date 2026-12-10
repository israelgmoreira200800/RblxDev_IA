# Plano de Script Sync do RELICS

Inspeção read-only em Edit: `ServerScriptService` contém 11 scripts; `ReplicatedStorage` 60; `StarterPlayer` 2; `ServerStorage` 115 scripts de desenvolvimento. Nenhum script nessas áreas apresentou atributos ou tags no próprio script no momento da inspeção.

`ServerScriptService.Relics` contém módulos e uma pasta de habilidades sem descendentes não-script. É o primeiro ramo candidato a sincronizar. `ServerScriptService.RelicsServer`, `StarterPlayer.StarterPlayerScripts.RelicsClient` e `StarterPlayer.StarterCharacterScripts.Animate` podem ser considerados individualmente.

**Não sincronizar `ReplicatedStorage.Relics` inteiro nem `ServerStorage.RelicsDev`:** eles têm muitos assets e instâncias não-script; Script Sync sincroniza apenas scripts e pastas, e ignorar metadados ou uma resolução de conflito incorreta pode confundir o estado do projeto. Primeiro mapear os ramos de código puros e comparar o conteúdo de ambos os lados.

Passos para ativar no Studio (apenas após backup local e com o `ClaudeBoss` definitivo instalado): selecionar o ramo candidato no Explorer → Script Sync → Sync with Directory → escolher `ClaudeBoss/source/ServerScriptService/Relics`. Na primeira resolução de conflito, revisar cada linha antes de escolher Studio ou disco. Testar uma edição reversível de comentário, confirmar ida e volta e salvar o place local. Repetir ramo a ramo. Não configurar sincronização para uma pasta temporária.

Estado: **preparado, não ativado**. O destino OneDrive não estava gravável por esta sessão; a etapa de UI e o teste bidirecional ainda dependem do `ClaudeBoss` definitivo.
