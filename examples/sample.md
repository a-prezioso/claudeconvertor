# md2pdf — Documento di Esempio

Questo file dimostra tutte le funzionalità supportate dal convertitore **md2pdf**.

## Formattazione del Testo

Puoi usare **grassetto**, *corsivo*, ***grassetto e corsivo***, e anche `codice inline`.

Ecco un [link di esempio](https://example.com) e del testo con ~~cancellatura~~.

## Liste

### Lista non ordinata

- Primo elemento
- Secondo elemento
  - Sotto-elemento A
  - Sotto-elemento B
- Terzo elemento

### Lista ordinata

1. Primo passo
2. Secondo passo
3. Terzo passo
   1. Sotto-passo 3a
   2. Sotto-passo 3b

## Citazioni

> "La semplicità è la raffinatezza suprema."
>
> — Leonardo da Vinci

> **Nota:** Le citazioni possono contenere **formattazione** e anche
>
> > citazioni annidate come questa.

## Blocchi di Codice

### Python

```python
def fibonacci(n: int) -> list[int]:
    """Genera la sequenza di Fibonacci fino a n elementi."""
    seq = []
    a, b = 0, 1
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq

if __name__ == "__main__":
    print(fibonacci(10))
```

### JavaScript

```javascript
const fetchData = async (url) => {
  try {
    const response = await fetch(url);
    const data = await response.json();
    return data;
  } catch (error) {
    console.error("Errore nel fetch:", error);
    throw error;
  }
};
```

### Bash

```bash
#!/bin/bash
for file in *.md; do
    echo "Convertendo: $file"
    md2pdf "$file" -o "${file%.md}.pdf"
done
echo "Conversione completata!"
```

## Tabelle

| Linguaggio | Paradigma      | Anno | Tipizzazione |
|------------|----------------|------|--------------|
| Python     | Multi-paradigma| 1991 | Dinamica     |
| Rust       | Multi-paradigma| 2010 | Statica      |
| Haskell    | Funzionale     | 1990 | Statica      |
| JavaScript | Multi-paradigma| 1995 | Dinamica     |

## Linea Orizzontale

---

## Immagini

Le immagini vengono gestite automaticamente con dimensionamento responsivo.

## Note a Piè di Pagina

Questo è un testo con una nota[^1] e un'altra nota[^2].

[^1]: Prima nota a piè di pagina con spiegazione dettagliata.
[^2]: Seconda nota a piè di pagina.

## Codice Inline in Contesto

Usa il comando `md2pdf input.md -o output.pdf` per convertire i tuoi file.
La variabile `result` contiene il percorso del PDF generato.

## Paragrafi di Testo

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor
incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis
nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu
fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in
culpa qui officia deserunt mollit anim id est laborum.
