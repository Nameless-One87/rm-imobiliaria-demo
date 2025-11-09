        # RM Imobiliária - Gerador de Orçamentos de Aluguel (Demo)

        Projeto demonstrativo para geração de orçamentos mensais de locação (casas, apartamentos e estúdios).
        Contém backend em Flask, estrutura orientada a objetos, exportação CSV com 12 parcelas e uma pequena interface web.

        ## Estrutura
        - app/
          - __init__.py
          - models.py           # Classes OOP para imóveis e lógica de orçamento
          - orcamento.py        # Serviço para gerar orçamentos e CSV
          - routes.py           # Rotas Flask (API + UI)
          - templates/index.html
          - static/style.css
        - run.py                # Entrypoint para executar a aplicação
        - requirements.txt
        - LICENSE
        - exemplo_orcamento.csv  # Exemplo gerado


## Como executar (local)

1. Criar ambiente virtual (opcional):

```bash
python -m venv venv
source venv/bin/activate  # linux/mac
venv\Scripts\activate     # windows
```

2. Instalar dependências:

```bash
pip install -r requirements.txt
```

3. Executar:

```bash
python run.py
```

Acesse http://127.0.0.1:5000

## Publicar no GitHub

1. Inicialize git e adicione os arquivos:

```bash
git init
git add .
git commit -m "Initial commit: RM Imobiliaria demo"
```

2. Crie um repositório no GitHub (nome sugerido: rm-imobiliaria-demo) e então:

```bash
git remote add origin https://github.com/<seu-usuario>/rm-imobiliaria-demo.git
git branch -M main
git push -u origin main
```

Ou use o GitHub CLI:

```bash
gh repo create rm-imobiliaria-demo --public --source=. --push
```

