# Gerador de orçamento

Script em Python que calcula o orçamento de uma landing page e monta a mensagem pra mandar pro cliente no WhatsApp.

Foi meu primeiro projeto em Python depois do básico.

## Regras de preço

- R$ 80 por seção da página
- +R$ 150 se tiver formulário de contato
- +30% se o prazo for menor que 7 dias

## Como rodar

```
python orcamento.py
```

## Exemplo

```
Olá, Dr. Carlos! Segue seu orçamento:
Landing page: R$ 819,00
Obrigado por escolher nossos serviços!
```

## O que aprendi

Comecei com tudo solto no código e depois separei em funções: uma calcula o total, outra formata o valor em reais e outra monta a mensagem.

Alguns erros que cometi no caminho: comparar com `sim` sem aspas, mostrar o total antes de somar o formulário, criar a função e esquecer de chamar ela, e sobrescrever o nome da função com um número sem querer. Também descobri que a ordem das contas muda o resultado (aplicar a urgência antes ou depois do formulário dá valores diferentes).

## Ideias pra depois

- separador de milhar (R$ 1.234,50)
- não quebrar quando a pessoa digita texto no lugar de número