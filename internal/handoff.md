# Guia de passagem do site

Para o agente que assume o dobshard.com tendo só este repositório. Este guia
reúne o que não dá para deduzir do código: de onde vêm os fatos, o que roda fora
do GitHub, o que o dono já decidiu e o que está pendente.

As regras continuam em [`../AGENTS.md`](../AGENTS.md), e os passos de cada tipo
de mudança, em [`agent-first-guide.md`](agent-first-guide.md). Atualizado em
27/12/2026, com o site na versão 3.4.0.

> Este repositório é público. Não registre aqui acessos, e-mails, endereços de
> servidor, dados do computador onde o jogo roda nem novidades não anunciadas.

## O que você precisa receber do dono

| Acesso | Para quê | Sem ele |
|---|---|---|
| Escrita neste repositório | Abrir PRs e publicar | Não dá para trabalhar |
| Leitura de `vktw/days-of-britannia-server` (privado) | Confirmar o que mudou em cada patch | Não documente regra de jogo; peça a fonte |
| Google Search Console de `https://dobshard.com/` | Acompanhar a busca | Peça os números ao dono |
| Hostinger | Só para falha de hospedagem ou troca de chave | O deploy normal não precisa |

As chaves do deploy são segredos do GitHub Actions; os nomes estão no
[`README.md`](../README.md). Você não precisa ver os valores.

## Publicação

- Merge na `main` publica o site inteiro. Trate todo merge como produção.
- O merge depende da aprovação do dono. A única exceção é a rotina automática,
  nas condições do `AGENTS.md`.
- Se o deploy falhar ao conectar na Hostinger, reexecute os jobs que falharam.
  Sem permissão para isso, o próximo merge na `main` publica tudo o que ficou
  para trás, porque o deploy envia o site completo.
- `docs/api/player-status.php` alimenta o contador de jogadores. Ele lê uma
  configuração que existe só na hospedagem, em uma pasta fora da área pública.
  Sem ela, responde estado `unknown`.

## Patch novo

As fontes ficam no repositório do servidor:

| Arquivo | O que traz |
|---|---|
| `Docs/Agent/RELEASES.md` | Versão em produção e versões apenas validadas |
| `Docs/Patches/<versão>.md` | Escopo do patch |
| `Scripts/Services/PatchNotes/PatchCatalog.cs` e `PatchCatalogEnglish.cs` | Texto para jogadores, em PT e EN |

1. Confirme que a versão está em produção. "Validada" ainda não é live. Se o
   `RELEASES.md` e o dono disserem coisas diferentes, pergunte.
2. Siga "Change the live version" no guia do repositório.
3. O PR pode ficar pronto antes do lançamento, como rascunho. Faça o merge só
   depois que o patch entrar no ar. Como o PR é público, ele antecipa as
   novidades: combine isso com o dono.
4. Troque a faixa de destaques da home (seção abaixo).

## Rotina diária

[`../scripts/reconciliacao_agendada.ps1`](../scripts/reconciliacao_agendada.ps1)
roda todo dia às 00:00 de Brasília, pelo Agendador de Tarefas do Windows, no
computador do servidor. Ela compara a versão em produção com `dob_version`. Se
o site estiver atrás, um agente (`opencode`) escreve a atualização, abre o PR,
faz o merge com o CI verde e resume a publicação em uma issue.

- A tarefa agendada e os logins do `git`, do `gh` e do `opencode` ficam só
  naquele computador. O GitHub não mostra se ela rodou.
- Mudança no script só vale depois que a cópia local for atualizada a partir da
  `main`.
- Mantenha o arquivo em UTF-8 **com BOM**. Sem ele, o PowerShell 5.1 corrompe os
  acentos.
- A publicação direta (`$AutoMerge = $true`) foi escolha do dono em 24/11/2026.
- Na home, a rotina muda só a versão e o nome da última atualização. A faixa de
  destaques e as fotos ficam para um PR feito à parte.
- Se você estiver preparando um patch à mão, publique antes das 00:00 do dia em
  que ele entrar no ar. Depois disso, a rotina pode abrir um PR concorrente.
- A execução de 22/12/2026 falhou por um arquivo em uso
  ([issue 70](https://github.com/vktw/days-of-britannia-pvp-wiki/issues/70),
  fechada em 27/12). O 3.3.0 e o 3.4.0 foram publicados à mão. A tarefa voltou a
  rodar em 27/12, mas sem versão nova: a parte que publica ainda não foi testada.
- Enquanto houver uma issue "[auto] Reconciliação bloqueada" aberta, a rotina não
  abre outra. Feche-a depois de resolver.

## Decisões do dono

| Tema | Decisão |
|---|---|
| Loja e doações | O shard não tem nenhuma das duas. Não sugira o contrário |
| Fotos do jogo | Peça ao dono, que as obtém no projeto do servidor. Não invente nem use imagem genérica |
| Destaques do patch na home | Cada patch grande ganha uma faixa própria com quatro cartões, que substitui a anterior. Os destaques permanentes ficam |
| Desempenho e saves | Não prometa que os saves não travam o jogo |
| Botões de download da home | Levam a "Primeiros passos", e não direto ao `.exe` (PR #69) |
| Nome do site | "Days of Britannia Shard", com "DoB Shard" nos títulos (PR #63) |
| Páginas para busca | Uma página por intenção. Hoje só existe a de shard brasileiro; PvP e "como jogar grátis" foram adiadas |
| Publicação | Depois do aval, conclua você mesmo. Não deixe cliques no GitHub para ele |

## Home

- **Faixa do patch:** seção `dob-patch-highlight` em `docs/index.md` e
  `docs/index.en.md`. Passos em "Replace the patch highlight band", no guia do
  repositório.
- **Temporadas:** `extra.dob_seasons` em `mkdocs.yml`. A troca pela data é
  automática, mas cada temporada nova precisa ser cadastrada e publicada.
- **Vídeos:** o trailer é `docs/assets/home/trailer.mp4`, com a música
  "Determined Pursuit", de Emma_MA (CC0).

## Busca e divulgação

A parte técnica está em `hooks/seo.py` e é explicada no guia do repositório.

- Em 08/12/2026 saíram o sitemap sem páginas de compatibilidade, o
  redirecionamento dos endereços antigos `/enX`, as imagens de prévia e as
  fontes locais (PR #62). Em 10/12, a marca nos títulos e a página de shard
  brasileiro (PR #63).
- A validação dos erros 404 antigos foi pedida no Search Console em 10/12/2026 e
  ainda corria em 21/12.

| Canal | Situação em 27/12/2026 |
|---|---|
| UO Servers | [Cadastrado](https://uoservers.com/server/dob-shard-days-of-britannia) |
| Ultima Codex | [Publicado](https://wiki.ultimacodex.com/wiki/Days_of_Britannia) |
| uo-is-not-dead | Na lista ([issue 199](https://github.com/felladrin/uo-is-not-dead/issues/199)) |
| Fórum ServUO | Texto pronto em [`divulgacao/`](divulgacao/README.md), não publicado |
| UOGateway | Cadastro não concluído; fale com o dono antes de tentar de novo |
| Redes | [X](https://x.com/dobshard), [Instagram](https://www.instagram.com/dobshard/), [YouTube](https://www.youtube.com/@DaysOfBritannia) e [Discord](https://discord.gg/e2VDbg2NYw) |

O dono não administra o canal do YouTube, então não conte com mudanças nas
descrições dos vídeos.

## Pendências

- [ ] **Temporada de janeiro de 2027:** a última cadastrada termina em
  31/12/2026. Sem uma nova, a home mostra o Natal como encerrado. O dono ainda
  precisa definir nome, datas, mecânicas, chefe e recompensas. Não invente.
- [ ] **Rotina diária:** conferir a primeira publicação automática depois do 3.4.0.
- [ ] **Páginas com fotos:** levar o modelo de `docs/sistemas/guerra-do-pantano.md`
  (foto, ficha rápida, passos e grade de itens) às outras páginas, com aval do dono.
  Feitas: Garra Vermelha, Chamado da Podridão e Tubarões; quatro chefes em Spawns
  raros têm foto. Faltam fotos de Seraphel, The Man in the Hedge, Medusa, Death
  Rider e Pesadelo, do tanque de tubarão e do marcador do Chamado no mapa.
- [ ] **ServUO:** atualizar o texto para a versão atual e publicar, com aval.

Ao concluir ou descobrir algo que o próximo agente precisaria perguntar,
atualize este guia no mesmo PR.
