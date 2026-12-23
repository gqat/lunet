# Montagem

As duas metades usam a **mesma placa**. Na esquerda, a face de cima é a que tem o contorno do RP2040-Zero (`F`). Na direita, vire a placa: a face de cima é a que tem o contorno do 74HC138 e os jumpers (`B`).

## O que vai em cada metade

| Peça | Esquerda | Direita |
|---|:---:|:---:|
| D1 a D18, SW1 a SW18, J1 | sim | sim |
| U1 (RP2040-Zero), R1 a R3 (10k) | sim | **não** |
| U2 (74HC138), C1 (100 nF) | **não** | sim |
| JP1 a JP3 | **abertos** | **fechados com solda** |

## Antes de pedir as peças

- **RJ45:** 8P8C, 90°, THT, padrão Amphenol 54602 / Ninigi GE: duas fileiras de 4 pinos a 2,54 mm e dois pinos-guia de 3,2 mm a 11,43 mm um do outro. Modelos com LED não servem.
- **Switches:** 5 pinos. Os pinos-guia plásticos alinham a tecla sem precisar da placa de switches.
- **RP2040-Zero:** sem pinos soldados. Monte **em soquete**, nunca encostado na placa: há furos do U2 embaixo dele.

## Passo a passo

1. **Hotswap (opcional):** soquetes na face de baixo de cada metade, dentro do contorno branco. Sem hotswap, os switches são soldados no passo 7.
2. **Diodos:** em cima. A faixa preta vai do lado da barra branca, no pad **quadrado**.
3. **Direita:** feche JP1, JP2 e JP3 com uma gota de solda.
4. **Direita:** solde o 74HC138 com o chanfro igual ao do desenho, e depois o C1.
5. **Esquerda:** solde R1 a R3 e os dois soquetes 1x9 do RP2040-Zero. O USB aponta para fora da placa.
6. **RJ45:** em cima, nas duas metades, com a abertura para fora.
7. **Switches e keycaps.** Com hotswap, na metade esquerda o switch entra girado 180° em relação à direita. Isso é normal.
8. **Case (opcional):** encaixe a placa de switches antes de soldar os switches; parafusos M2 x 5 na bandeja.

## Teste antes de ligar no computador

Com o multímetro em continuidade e sem o RP2040-Zero no soquete:

- 3V3 e GND **não** podem apitar entre si, em nenhuma das metades.
- Com o cabo ligado, GND e 3V3 de uma metade apitam com os da outra.

Use cabo **direto** (as duas pontas com a mesma ordem de cores). Cabo crossover não funciona.

## Problemas comuns

| Sintoma | Causa provável |
|---|---|
| Uma tecla não responde | Diodo invertido ou solda fria no switch |
| Uma linha inteira da direita não responde | JP1, JP2 ou JP3 aberto |
| Metade direita morta | Cabo crossover, 74HC138 invertido ou sem alimentação |
| Metade direita com a ordem das colunas trocada | Solda fria nos pinos 1 a 3 do 74HC138 |
