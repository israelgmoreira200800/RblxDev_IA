# Places e modelos de referência

`place-sources.json` contém caminhos locais, tamanhos e SHA-256. É um inventário de arquivos, não uma validação de funcionamento, propriedade ou compatibilidade. Atualize com `python scripts/build-catalog.py` depois de adicionar arquivos.

| Fonte | Uso pretendido | Estado da análise |
| --- | --- | --- |
| RELICS_VisualSlice | Projeto principal; preservar o combate e movimento aprovados | Inspecionado parcialmente via Studio; não publicar |
| Advanced R15 Movement System | Referência de rig, poses e transições | Inspeção estrutural em Edit; 25 Animation; permissões e comportamento pendentes |
| Advanced Dynamic Movement System V4.1 | Referência de movimento dinâmico | DataModel pendente |
| Mostrurio de VFX | Vitrine de Fireball, Crystaline Quark, Zenith, explosões e outros efeitos | Inspeção estrutural em Edit; visual, permissões e desempenho pendentes |
| uniusvfx | Efeitos de dash, arco, feixes e espada | Nomes preliminares da skill local; validar visualmente |
| Campos de Treinamento | Possível ambiente de teste | DataModel pendente |
| rickdev | Referência ainda sem classificação | Origem, scripts e licença pendentes |
| 100+ Combat VFX Pack | Referência de recursos e composição | Vitrine em outro Studio; inspeção estrutural; origem e permissões pendentes |

Antes de reutilizar qualquer asset externo, seguir `REUSE_WORKFLOW.md`. Não copiar um sistema completo para dentro do RELICS. Registrar caminho preciso no DataModel, dependências, assets e permissões por item aprovado.

Veja `STUDIO_INSPECTIONS.md` para os achados observados, separados das hipóteses e dos testes ainda não executados.
