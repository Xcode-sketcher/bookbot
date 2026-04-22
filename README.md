# bookbot

Bookbot é um bot que analisa e classifica por letra a quantia de caracteres presente e quantidade de palavras de determinado livro.

Bookbot é uma aplicação de CLI construida utilizando python3.

## Instalação e execução

Clone o repositório

```bash
git clone https://github.com/Xcode-sketcher/bookbot
```

Entre no diretório do projeto

```bash
cd ./bookboot
```

Garanta que o Python3 esteja instalado em sua maquina.

```bash
python3 --version
```

Execute a aplicação

```bash
python3 main.py <caminho_do_livro>
```

## Exemplo de saida

```bash
============ BOOKBOT ============
Analyzing a book found at books/frankenstein.txt
----------- Word Count ----------
Found 75767 total words
--------- Character Count -------
e: 44538
t: 29493
a: 25894
o: 24494
i: 23927
n: 23643
s: 20360
r: 20079
h: 19176
d: 16318
l: 12306
m: 10206
u: 10111
c: 9011
f: 8451
y: 7756
w: 7450
p: 5952
g: 5795
b: 4868
v: 3737
k: 1661
x: 691
j: 497
q: 325
z: 235
æ: 28
â: 8
ê: 7
ë: 2
ô: 1
============= END ===============
```
