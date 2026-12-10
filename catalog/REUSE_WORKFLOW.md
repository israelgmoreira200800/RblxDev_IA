# Reaproveitamento seguro entre places

1. Abrir o place de referência em outra instância do Studio, sem fechar a sessão principal. Não usar Play nem executar scripts de uma vitrine desconhecida para inspecionar seu design.
2. Inventariar caminhos exatos no DataModel, classes, scripts, remotes, attachments, texturas, meshes, sons, animações e IDs. Capturar uma imagem de referência por efeito selecionado e registrar a câmera/escala.
3. Identificar origem e autorização de uso. Um asset privado pode não carregar no RELICS mesmo que esteja visível na vitrine. Confirmar a permissão da experiência para cada ID antes de depender dele.
4. Separar aparência de lógica. Extrair somente peças aprovadas para um ambiente de teste isolado, revisar scripts e dependências, e reconstruir o controlador dentro dos sistemas existentes do RELICS.
5. Comparar visualmente com a referência. Conferir textura, escala, orientação, timing e limpeza. Medir custo com vários efeitos simultâneos.
6. Registrar em `catalog/asset-decisions.csv` o item, origem, decisão, substituições, teste e responsável. Fazer backup local antes de editar o RELICS. Nunca publicar sem pedido explícito.

Não inserir o modelo inteiro de terceiros no jogo só porque parece bom na vitrine. Recriar o efeito quando licença, scripts ou IDs não puderem ser verificados.
