# Instruções portáveis para assistentes de IA

Este projeto pode ser usado por qualquer assistente que consiga ler os arquivos e executar Python. As decisões de feedback ficam em `memory/lessons.jsonl`, com formato aberto JSON Lines; o comando independente de fornecedor é `scripts/visual-memory.py`. O arquivo `memory/README.md` explica os campos e os comandos. Se a IA não tiver acesso ao terminal, forneça a ela os resultados da busca ou as linhas relevantes do JSONL e registre o feedback manualmente depois.

## Rotina obrigatória para trabalho visual

1. Identifique o jogo e o arquivo/instância do Studio. Não use uma lição de RELICS como regra para outro jogo. Consulte as instruções próprias do jogo.
2. Antes de desenhar animação, VFX, modelagem, câmera, áudio, movimentação ou habilidade, rode `python scripts/visual-memory.py search --project NOME_DO_JOGO --domain vfx` (ajuste a área). Consulte também termos da habilidade em `--query`. O comando inclui registros globais relevantes.
3. Preserve aspectos aprovados, evite padrões rejeitados e trate preferências como direção, sem afirmar que foram testadas. Se uma decisão nova corrigir uma antiga, use a mais recente e explique o contexto.
4. Inspecione o projeto e implemente uma mudança verificável. Diferencie resultados observados de planos. Não publique ou importe assets sem autorização aplicável. Mantenha mecânicas de jogo validadas pelo servidor e verifique a experiência no Studio.
5. Após o usuário avaliar, registre cada ponto distinto com `python scripts/visual-memory.py add --project NOME_DO_JOGO --domain vfx --subject ASSUNTO --verdict VEREDITO --feedback TEXTO --lesson REGRA --source ORIGEM`. Só use `approved` com aprovação explícita do usuário. Use `needs-work` para autocrítica e problemas ainda pendentes.

A memória não treina nem modifica o modelo automaticamente. Ela melhora as próximas respostas apenas quando o assistente a lê e aplica. Não guarde credenciais ou dados pessoais no histórico.

## Para chat sem integração com arquivos

Cole no início da conversa: "Use as instruções de `AI_INSTRUCTIONS.md` e as lições relevantes de `memory/lessons.jsonl`. Antes de criar a próxima habilidade, consulte o projeto e a área. Depois do meu feedback, devolva um comando `add` fiel para registrar a decisão. Não trate sua própria avaliação como aprovação minha."
