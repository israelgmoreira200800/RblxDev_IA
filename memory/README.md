# Memória visual compartilhada

Este é um caderno de feedback consultável por qualquer IA, não um treinamento automático dos pesos de um modelo. Cada linha em `lessons.jsonl` é um objeto JSON UTF-8 com `id`, `created_at`, `project`, `domain`, `subject`, `verdict`, `feedback`, `lesson`, `source` e `evidence`. A memória melhora as próximas decisões quando o assistente a consulta; não altera jogos nem garante qualidade por si só. `AI_INSTRUCTIONS.md` contém o fluxo comum.

Antes de criar uma habilidade, consulte o projeto e a área, incluindo lições `global`:

```powershell
python scripts/visual-memory.py search --project RELICS --domain vfx
python scripts/visual-memory.py search --project RELICS --query "corte sombra"
```

Depois do feedback, registre a frase ou um resumo fiel e a consequência prática:

```powershell
python scripts/visual-memory.py add --project RELICS --domain vfx --subject "Habilidade Z" --verdict approved --feedback "O Z está ótimo" --lesson "Preservar os elementos aprovados ao iterar" --source "feedback direto do usuário"
```

Vereditos: `approved` só com aprovação explícita do usuário; `rejected` para rejeição; `needs-work` para problemas e revisão; `preference` para direção artística. Resultados de teste não viram aprovação artística. Use `global` apenas para uma preferência que se aplica de fato a todos os projetos. Para correções de uma lição, acrescente um novo registro indicando o antigo no assunto ou na lição; o histórico fica auditável. Não armazene senhas, tokens nem dados pessoais. Adicione `--evidence` com o caminho/URL de vídeo ou captura quando existir. Rode `python scripts/visual-memory.py validate` para verificar a integridade.
