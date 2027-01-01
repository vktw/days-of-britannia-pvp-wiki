---
description: "DoB Razor: assistente incluído no launcher oficial, como ele inicia e o que faz."
---

# DoB Razor

O launcher oficial inicia automaticamente o **DoB Razor** junto com o cliente. Não é necessário abrir o assistente manualmente.

O DoB Razor é uma versão independente baseada no Razor CE 1.10.85.0. A versão atual é a `1.10.85.0-dob.13`, que o launcher instala para todos. Tudo nesta página já vem nela, menos a seção da **dob.21**, que está só no canal beta.

## Funções reutilizáveis

```text
def anunciar item quantidade
    sysmsg 'Item:' item
    sysmsg 'Quantidade:' quantidade
enddef

call anunciar 'Bandage' 50
```

- `def` e `enddef` delimitam a função e seus parâmetros locais.
- `call` executa a função; a quantidade de argumentos deve corresponder aos parâmetros declarados.
- `return` encerra a função atual sem produzir um valor.
- As funções podem chamar umas às outras, com limite de 32 chamadas simultâneas.

As declarações podem aparecer antes ou depois da chamada. Cada execução mantém seus parâmetros em um escopo local, inclusive em chamadas aninhadas.

### Exemplo com rota e parâmetros

```text
def ir_para x y
    walkto x y any 1 run
enddef

call ir_para 2574 478
```

Os parâmetros existem apenas dentro da função. A função só é executada por
`call`; `return` encerra imediatamente a execução da função atual.

## Rotas automáticas

### `walkto`

Calcula uma rota usando o pathfinding do Razor:

```text
walkto X Y [Z ou any] [distância] [run]
```

- `X` e `Y` indicam o destino.
- `Z` exige o nível exato; `any` ignora a altura e busca apenas `X` e `Y`.
- `distância` define quantos tiles do destino ainda contam como chegada.
- `run` solicita movimento correndo no ClassicUO.

```text
walkto 2558 504 0 1 run
walkto 2548 501 any 1 run
```

`walk` envia somente um passo em uma direção, como `walk 'North'`. `walkto`
calcula uma rota completa e contorna obstáculos conhecidos pelo cliente. Em
pontes, rampas, rios ou mudanças de altura, prefira vários `walkto` como
waypoints.

### `walkstop`

Cancela uma rota de `walkto` em andamento:

```text
walkstop
```

## Coordenadas e loops booleanos

As expressões `x`, `y` e `z` retornam a posição atual do personagem no
ClassicUO e podem ser usadas em `if` e `while`:

```text
if y > 499
    sysmsg 'O personagem saiu da área da mina.'
    walkto 2574 478 any 1 run
endif
```

`while true` repete continuamente até `break`, `return` ou `stop`. Também são
aceitos `while false`, `not true` e `not false`.

```text
while true
    say 'Executando macro'
    wait 1000
endwhile
```

## Itens, containers e registro

### `findtypein`

Procura um tipo de item somente dentro do container informado:

```text
findtypein container graphic [hue] [recursive]
```

Ao encontrar, retorna `true` e salva o serial no alias `found`. `hue -1` aceita
qualquer cor; `recursive true` inclui containers internos.

```text
if findtypein resource_chest 0x1BF2 0 true
    sysmsg "Encontrei ingots"
endif
```

### `counttypein`

Conta a quantidade total do item no container informado e soma pilhas:

```text
counttypein container graphic [hue] [recursive]
```

```text
if counttypein backpack 0x1BF2 0 true < 100
    sysmsg "Tenho menos de 100 ingots"
endif
```

### `moveitem`

Transfere um item de forma controlada:

```text
moveitem item destination [amount] [timeout]
```

```text
if findtypein resource_chest 0x1BF2 0 true
    moveitem found backpack 100 30000
endif
```

O comando espera a fila compartilhada, executa um único `lift` seguido de
`drop`, aguarda a liberação do cursor e aplica 150 ms de intervalo antes de
continuar. Ele não interfere em Dress, Restock ou Organizer.

### `log`

Acrescenta uma linha com data e hora em um arquivo de texto dentro de
`Scripts\Logs`:

```text
log "arquivo.txt" "mensagem" [outros valores]

log "blacksmith.txt" "Quantidade de ingots:" counttypein backpack 0x1BF2 0 true
```

Somente arquivos `.txt` são aceitos. Caminhos absolutos, `..\` e gravação fora
de `Scripts\Logs` são bloqueados; o conteúdo anterior do arquivo não é apagado.

### Limites de segurança

- `findtypein` e `counttypein` não procuram no chão, em corpses ou no mundo.
- Containers externos precisam estar abertos, conhecidos e próximos.
- `moveitem` não permite autoloot, corpses, itens soltos no chão nem
  transferência direta entre dois containers externos.
- Pelo menos um lado da transferência precisa pertencer ao jogador.
- A atualização não substitui login, senha, perfis, scripts, macros, hotkeys ou
  configurações do jogador.

## Arcanos em hotkeys, macros e scripts

As **32** magias dos [Arcanos](../sistemas/arcana.md) funcionam no Razor como as outras:

- **Hotkey:** ficam em `Hot Keys > Spells > Arcana`.
- **Macro:** ao gravar, a magia entra na macro e volta a ser usada na repetição.
- **Script:** use o nome da magia.

```text
cast 'Pluvia Ignea'
```

## Voltar depois de uma queda

Se a conexão cair, o Razor pode retomar sozinho a macro em loop ou o script que
estava rodando. A opção é `Resume macro/script after disconnect`, em
`Macros > Options`, e já vem ligada.

Quando o mesmo personagem volta, o Razor avisa, espera **10** segundos e recomeça
**do início**. Ele não recomeça se:

- você saiu do jogo de propósito ou fechou o cliente;
- a macro não estava em loop, ou já estava parada ou pausada;
- o personagem está morto quando o aviso termina;
- você andou, apertou a hotkey de parar ou iniciou outra coisa durante o aviso.

## Compatibilidade e diagnóstico

Scripts que não usam as novas funções devem continuar funcionando como antes. Nos testes publicados do projeto, comandos como `wait` e `target`, além de pausa e cancelamento, preservam seu comportamento normal dentro das funções.

Os erros continuam indicando as linhas originais no editor, facilitando localizar funções ausentes, argumentos incorretos, definições incompletas e chamadas excessivamente profundas.

## Novidades da dob.21, no canal beta

!!! warning "Só para quem está no canal beta"
    A **dob.21** é opcional e está apenas no canal beta do launcher. Quem está no
    canal estável usa a **dob.13** e ainda **não tem** nada desta seção.

**Para testar:** no launcher, abra **Configurações**, vá em **Canal de
atualizações** e entre no beta. O launcher oferece uma atualização opcional por
vez; se aparecer outra antes do Razor, instale e volte. **Para desfazer:**
**Configurações** e **Restaurar versão anterior**.

### Magia com alvo em uma linha

```text
cast 'magia' alvo
```

O Razor responde o cursor assim que ele abre. O alvo pode ser `'self'`,
`'lasttarget'`, um serial ou uma variável.

```text
cast 'Heal' 'self'

if lasttargetexists
    cast 'Harm' 'lasttarget'
endif
```

- **Não use** `waitfortarget` nem `target` depois: o cursor já foi respondido.
- Antes da magia, o Razor fecha o cursor aberto e limpa a fila de alvos. O seu last target não muda.
- Magia ofensiva em `'lasttarget'` nunca vai em você, em amigo, na party ou em alguém fora da tela. Com serial ou variável, a escolha é sua: ela só não sai se o alvo estiver fora da tela.
- Se o alvo não existe, a magia não sai e o Razor avisa. É o caso de `cast 'Heal' 'friend'` sem a variável `friend`.
- Se o servidor recusar a magia, por falta de mana, por exemplo, o alvo é esquecido.
- Em duas magias quase juntas, vale o alvo da última.
- `cast 'Heal'` sozinho continua abrindo o cursor.

### `lasttargetexists`

É verdadeira quando o último alvo é uma criatura ou um jogador na tela, e não é
você, amigo ou alguém da party. Amigos são os dos grupos ligados na aba `Friends`.
Com Smart Targeting, vale o último alvo ofensivo.

```text
if lasttargetexists
    attack 'lasttarget'
endif
```

### `property` e `waitforprops`

Leem números do tooltip de um item:

```text
waitforprops serial [timeout]
property 'nome' serial
```

| Nome | O que devolve |
|---|---|
| `weight` | O peso do item: a pilha inteira, ou o recipiente com o conteúdo |
| `durability` | A durabilidade atual |
| `maxdurability` | A durabilidade máxima |
| `charges` | As cargas de ferramentas, instrumentos e kegs |

`waitforprops` pede o tooltip e espera por ele, **2000** ms por padrão. `property`
devolve **0** quando não sabe o valor, então teste `> 0` antes:

```text
if findtype 0x09CC backpack as fish
    waitforprops fish 2000
    if property 'weight' fish > 0 and property 'weight' fish < 150
        lift fish
        drop 'ground'
    endif
endif
```

`charges` não lê wands, arcane clothing, repair kits nem veneno em arma. `weight`
sozinho continua sendo o peso que o personagem carrega.

### Correções em scripts

- **Ponto e vírgula:** dentro de aspas, não corta mais o texto, como em `say 'um; dois'`. Em comentário, não para mais o script. Só cuidado: se depois do `;` vier um comando válido, ele roda, como em `# nota; wait 500`.
- **`overhead 'texto' cor serial`:** agora aparece sobre a criatura, o jogador ou o item. A cor é obrigatória; use `0` para nenhuma.
- **`attack` com serial:** não dá mais erro quando você ainda não mirou em nada desde o login.
- **`hotkey 'Set Last Target'`:** o nome em inglês funciona em qualquer idioma do Razor.
- **`script 'nome'` na primeira linha:** agora roda o outro script, como já fazia nas outras linhas.

### Lista de scripts

- **Ver as hotkeys:** ligue `Show hotkeys in the script list` em `Scripts > Options`, ou clique com o botão direito na lista. Vem desligado.
- **Renomear categoria:** botão direito nela e `Rename category`.
- **A hotkey não se perde mais** ao renomear um script ou categoria, ou ao mover um script. O nome novo também vai para os outros perfis, as macros e as chamadas `script 'nome'`. Feche os outros clientes antes de renomear.
- **Botão direito:** nas listas de scripts e macros, escolhe o item que está sob o mouse.
- **`Scripts\Logs`:** não aparece mais como categoria, e `Logs` não é aceito como nome de categoria. Os arquivos do comando `log` continuam lá.
- **`Set` e `Unset`:** depois de definir a hotkey de um script, macro ou agente, o Razor volta para a aba de onde você veio, com o mesmo script escolhido e o texto que você ainda não salvou. Se a tecla já está em uso e você responde `No`, ele fica em `Hot Keys`.

### Outras correções

- Os botões de copiar serial, id e cor das janelas `>info` e `>sysmsgs` voltaram a funcionar.
- As atualizações não apagam mais os contadores que você criou.

### Seus scripts antigos

Scripts da dob.13 continuam funcionando. A única diferença: um alvo válido, ou um
nome entre aspas, escrito depois da magia antes era ignorado e agora vira o alvo.
Se a linha seguinte responde o cursor com `waitfortarget` ou `target`, nada muda.
A atualização preserva perfis, macros, scripts e contadores.
