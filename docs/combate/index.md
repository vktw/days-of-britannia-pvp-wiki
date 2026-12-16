---
description: "Como funciona o PvP do Days of Britannia: pressão e resposta, dano físico, magia, cura, poison, fields e invisibilidade."
---

# PvP

## Pet próprio no 2.9.0

Atacar o próprio pet ou invocação não inicia o bloqueio de combate de **2
minutos** e não torna o jogador criminoso; isso permite usar portais de evento,
entrar na Arena ou no Free-for-All e usar Shrink Potion logo depois. Atacar o
pet de outro jogador continua contando como combate.

O PvP customizado de Days of Britannia roda em um emulador moderno e é baseado
em pressão e resposta, não em uma rotação fixa. O jogador combina dano físico,
magia e poison para obrigar uma
resposta defensiva; depois administra vida, mana, bandages e posicionamento até
criar uma janela de finalização.

Fora da Arena e durante a luta na Arena, o ruleset de PvP é o mesmo: chance de
acerto, dano, poison, cura, bandage, cast delay e custo de mana seguem as mesmas
regras. A Arena acrescenta fluxo de sessão, preparação, limite de área e loot;
essas diferenças estão descritas em [Arena e treinamento](../arena.md).

## Como funciona uma luta

- **Criar pressão:** use uma arma, poison ou magia para manter o adversário
  respondendo em vez de atacar livremente.
- **Forçar a resposta:** dano acumulado, poison e controle podem obrigar o alvo
  a usar bandage, potion, proteção ou movimento.
- **Ler o compromisso:** uma bandage, um cast longo ou uma defesa consumida abre
  uma oportunidade, mas também pode ser uma isca. O objetivo é reconhecer a
  janela, não repetir uma sequência automática.
- **Finalizar:** Flame Strike (FS), Lightning e Harm são exemplos de magias usadas
  para confirmar dano quando a recuperação do alvo está limitada.

## Pressão física, mágica e poison

O pacote de pressão mais consistente mistura fontes que exigem respostas
diferentes:

- **Arma melee ou archery:** mantém dano físico e ameaça de acerto enquanto o
  alvo tenta se reposicionar.
- **Poison:** cria dano recorrente e faz a bandage virar uma decisão imediata.
- **Magery:** alterna pressão, controle e confirmação. O alvo imediato é
  escolhido antes do cast delay; o efeito só é liberado ao fim desse tempo.

## Bandage e poison

O tratamento da bandage é escolhido automaticamente quando ela começa:

- se houver poison no início, a aplicação tenta curá-lo imediatamente;
- essa aplicação de cura de poison não recupera vida;
- uma bandage normal de vida ou bleed termina em 3,5 segundos;
- poison aplicado depois do início não substitui o tratamento de vida ou bleed
  que já foi escolhido;
- iniciar uma magia aceita cancela uma bandage pendente.

Por isso, aplicar poison não é apenas causar dano: é testar se o adversário vai
gastar a resposta agora. Da mesma forma, atacar durante a janela de tratamento
é uma decisão de tempo, não uma garantia de dano.

## Cast delay e mana

Estes são os valores base das magias de Magery mais relevantes para o PvP. O
cast delay é fixo por magia neste ruleset; FC e FCR não o alteram. O custo é o
gasto base de mana da magia; LRC e LMC não reduzem os custos neste ruleset.

| Magia | Papel no PvP | Cast delay | Mana |
| --- | --- | ---: | ---: |
| Magic Arrow | Pressão barata | 1,0 s | 4 |
| Harm | Pressão curta | 1,0 s | 6 |
| Fireball | Pressão mágica | 2,5 s | 9 |
| Lightning | Finalização rápida | 2,5 s | 11 |
| Mind Blast | Ofensiva | 3,0 s | 14 |
| Energy Bolt | Ofensiva | 3,5 s | 20 |
| Explosion | Ofensiva com impacto atrasado | 3,5 s | 20 |
| Flame Strike | Finalização pesada | 3,5 s | 40 |
| Paralyze | Controle e abertura | 2,5 s | 14 |
| Cure | Cura poison | 1,5 s | 6 |
| Heal | Cura | 1,0 s | 4 |
| Greater Heal | Cura forte | 2,5 s | 11 |
| Protection | Defesa | 1,4 s | 6 |
| Reactive Armor | Defesa contra melee | 1,0 s | 4 |
| Magic Reflection | Defesa contra magia | 4,0 s | 14 |

O delay da tabela é o tempo de conjuração, não necessariamente o instante do
impacto visual. Algumas magias têm uma espera adicional até o dano chegar ao
alvo.

Abrir o target de uma segunda magia não interrompe uma conjuração em andamento.
O fizzle, com perda normal de reagentes e mana, acontece quando um alvo válido
inicia o segundo cast.

Dano recebido também pode interromper a conjuração de **Dispel Field** e **Mass
Dispel**, como já ocorre com **Teleport**, **Recall** e **Gate Travel**.

## A janela de finalização

“Finisher” descreve uma decisão de timing, não uma rotação obrigatória:

- **Lightning** é uma confirmação direta e mais rápida, adequada quando a
  recuperação do alvo está comprometida.
- **Flame Strike** exige um compromisso maior de tempo e mana, mas é uma opção
  de dano direto pesado para uma janela bem preparada.
- **Harm** tem cast muito curto e alcance curto; no PvP causa 5–7 de dano e
  funciona como pressão ou confirmação quando a distância permite.

Exemplos práticos, sem transformar a luta em uma sequência fixa:

- uma arma com poison força o alvo a iniciar uma bandage; acompanhe o
  compromisso e procure Lightning ou Flame Strike quando a recuperação não
  puder responder ao impacto;
- Fireball ou Explosion podem manter a pressão enquanto você administra mana e
  posição; Lightning pode confirmar a janela seguinte;
- Paralyze pode criar espaço, mas o alvo pode renovar a defesa ou quebrar o
  efeito, então o cast deve ser lido junto com a resposta adversária.

## Poison quebra Paralyze no 2.11.0

Cada impacto de **Poison** ou **Poison Field** que atinge um alvo quebra **Paralyze**, mesmo quando o veneno é resistido, em PvP e PvM. Os ticks posteriores do veneno não quebram o efeito.

## Defesa que compra tempo

- **Parrying:** em golpes diretos no PvP, a chance escala com a Parrying base e
  chega a **20% em 100.0**. Um Parry bem-sucedido pode zerar o golpe direto.
- **Protection:** dura 90 segundos e reduz parte do dano restante depois das
  outras etapas de absorção.
- **Reactive Armor:** dura 90 segundos e devolve parte do dano melee ao
  atacante.
- **Magic Reflection:** possui uma carga contra a próxima magia ou field
  nocivo elegível.
- **Armor Rating:** armaduras e shields exibem um valor calculado pelo custo de
  ingots, material e tier de proteção. Golpes diretos contra jogadores usam a
  absorção global do Armor Rating equipado; não há uma rolagem pública por
  região corporal.

Depois da absorção normal, o dano físico final entre participantes de PvP fica
limitado a **40 Hits por troca**. Esse teto não limita golpes PvM comuns nem
altera dano mágico, poison ou outras fórmulas do ruleset.

Defesa não é apenas esperar a vida subir: ela compra o tempo necessário para
reposicionar, recuperar mana ou preparar a próxima resposta.

## Snooping e Stealing em PvP

Consulte [Thief: Snooping e Stealing](../sistemas/thief.md) para o fluxo completo de inspeção, roubo, retaliação e estado cinza.

Snooping respeita um intervalo de **4 segundos**. Se uma tentativa for bloqueada
por cooldown, você recebe o tempo restante e não vê o conteúdo. É possível
inspecionar e abrir containers vinculados ao starter kit, inclusive com outros
itens vinculados dentro; usar, mover, trocar ou roubar esses itens continua
bloqueado.

Uma vítima de Snooping pode retaliar diretamente contra o snooper por **2
minutos**, sem criminalidade ou intervenção de guards. O direito vale apenas
entre aquele par e não persiste ao sair do jogo.

Em um roubo PvP, a vítima recebe o nome do ladrão e pode retaliar diretamente:
por **2 minutos** se a tentativa falhar ou **20 minutos** se for bem-sucedida.
Essa retaliação também não gera criminalidade nem intervenção de guards e vale
somente entre vítima e ladrão. Se o ladrão morrer nos **20 minutos após um
roubo bem-sucedido**, itens stackáveis roubados retornam ao dono na quantidade
exata que ainda existir; itens consumidos e containers não retornam.

Ao alcançar **5 roubos PvP bem-sucedidos**, o personagem fica cinza e pode ser
atacado por qualquer jogador sem ser considerado criminal. Guards não
interferem, e bancos, vendors e moongates continuam funcionando. A contagem
diminui em **1 a cada 6 horas de jogo**; murderer tem precedência. Diga
`*i must consider my sins*` para consultar a contagem. A [Thieving Cape de DoB
Cloth](../craft/tailoring.md) pode ocultar o estado cinza de quem ainda não
revelou o usuário. No 3.2.0, esse comando também abre a janela **Meus Pecados**, com kills recentes, kills totais e steal counts, o tempo até a próxima queda e um botão independente para pausar cada decadência. A pausa não tem limite; ao retomar, o relógio continua do ponto em que parou.

## Caça aos Assassinos no 3.1.0

Ao reportar um assassino em Felucca, você pode debitar gold do banco (mínimo de
**5.000**) para colocá-lo como procurado. Se o valor for recusado (baixo demais,
não é número ou banco sem saldo), uma janela pequena dá mais uma tentativa.

Em morte válida no mundo aberto, o gold é queimado e o caçador recebe a cabeça
do assassino como troféu. Os caçadores entram em dois novos rankings no
`.rankings`, que não mostram valores, e podem ganhar títulos ao vivo e **6**
títulos permanentes de conquista.

## Depois do PvP

No 1.3.0, **Spirit Speak** não cura em PvP: até **2 minutos** depois de luta
contra jogadores, ou em luta de arena, os espíritos se calam. Lutar contra
jogadores também não tira mais as recompensas de PvM: quem brigou por um spot
ganha XP, tinta, deed, Frostmarks e drops normalmente. As Maestrias, porém,
não valem em PvP: por **2 minutos** após luta contra jogadores elas não se
aplicam, nem contra criaturas.

!!! success "Status: 0.45.0"
    Esta página resume o ruleset ativo no servidor oficial. Os valores de
    gameplay foram conferidos na fonte oficial do servidor.
