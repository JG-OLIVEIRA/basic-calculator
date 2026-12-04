# Calculadora Básica

Calculadora simples com interface gráfica feita em Python com **Tkinter**, com tema escuro e suporte a teclado.

## Funcionalidades

- Operações básicas: adição, subtração, multiplicação e divisão
- Porcentagem (`%`) e inversão de sinal (`±`)
- Números decimais usando vírgula (`,`)
- Linha de histórico mostrando a última expressão calculada
- Apagar último caractere (`⌫`) e limpar tudo (`C`)
- Tratamento de erros, incluindo divisão por zero
- Avaliação **segura** de expressões via `ast` (sem uso de `eval`)

## Requisitos

- Python 3.8 ou superior
- Tkinter (já incluso na maioria das instalações do Python)

No Linux, caso o Tkinter não esteja instalado:

```bash
sudo apt install python3-tk
```

## Como executar

```bash
python main.py
```

## Atalhos de teclado

| Tecla                  | Ação                 |
|------------------------|----------------------|
| `0`–`9`                | Digitar números      |
| `+` `-` `*` `/`        | Operadores           |
| `.` ou `,`             | Separador decimal    |
| `%`                    | Porcentagem          |
| `Enter`                | Calcular (`=`)       |
| `Backspace`            | Apagar último dígito |
| `Esc` ou `Delete`      | Limpar (`C`)         |

## Estrutura do projeto

```
basic-calculator/
├── main.py     # Lógica de cálculo e interface gráfica
├── LICENSE
└── README.md
```

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
