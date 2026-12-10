# Teste repetível no Studio

Use `TEST_MATRIX.csv` como execução, não como resultado já obtido. Preencha `status`, data, place hash e evidência por caso. Para um teste real de multiplayer, iniciar `Server & Clients` com dois clientes; um teste solo não comprova dano aplicado uma vez entre clientes.

1. Confirmar instance ID e arquivo local do RELICS. Salvar backup antes de qualquer edição. Registrar SHA-256 do place.
2. Para gameplay, validar miss, hit, cooldown, interrupção, dois alvos e morte/respawn pelo estado do servidor. Não concluir a partir de VFX client-only.
3. Rodar combo completo com habilidade desligada. Comparar dano, hitbox, animação, corrida, dash, travessia e câmera.
4. Rodar dois clientes, observar o alvo de cada lado e medir saúde no servidor antes/depois. Repetir combo/cast várias vezes.
5. No simulador de dispositivos, testar controles e layout. Perfilar um cast e vários casts simultâneos em qualidade normal e baixa; registrar baseline e dispositivo.
6. Conferir Output. Parar o teste. Inspecionar ausência de partes temporárias e conexões persistentes. Preencher o CSV e relatar apenas os casos executados.

Não adicionar scripts de teste permanentes ao place nesta etapa. A automação de input pode ser criada dentro de uma sessão de teste isolada depois de definir os casos e os controles reais de cada habilidade.
