# 🛡️ SENTINELA MOSAIC

Sistema de análise comparativa de dados de vibração para monitoramento de equipamentos da MOSAIC-UBERABA.

## 📋 Descrição

O Sentinela MOSAIC é uma aplicação web desenvolvida em Python com Streamlit que permite comparar métricas de vibração (velocity, temperature e acceleration) entre dois períodos diferentes, facilitando a identificação de variações significativas nos equipamentos monitorados.

## ✨ Funcionalidades

- 📁 Upload de arquivos CSV do dia atual e dia anterior
- 🔍 Filtros inteligentes com lógica OU e E:
  - **Velocity, Temperature, Acceleration**: Lógica OU (passa em pelo menos um)
  - **Porcentagem**: Lógica E (considera apenas aumentos positivos)
- 📊 Visualização interativa com cores:
  - **Normal** (verde)
  - **Alerta/A1** (amarelo)
  - **Intervenção/A2** (vermelho)
- 📥 Export para Excel com formatação automática e células coloridas
- 📈 Estatísticas resumidas dos filtros aplicados
- 🔗 Links diretos para visualização detalhada no spot-viewer
- 📅 Formatação automática de datas

## 🚀 Como Rodar Localmente

### 1️⃣ Instalar Python
Certifique-se de ter o Python 3.8 ou superior instalado:
```bash
python --version
```

Se não tiver, baixe em: https://www.python.org/downloads/

### 2️⃣ Instalar as Dependências
Abra o terminal na pasta do projeto e execute:
```bash
pip install -r requirements.txt
```

### 3️⃣ Rodar a Aplicação
```bash
streamlit run app.py
```

A aplicação abrirá automaticamente no navegador em `http://localhost:8501`

## 📦 Deploy na Nuvem

### Opção 1: Streamlit Cloud (GRÁTIS e FÁCIL) ⭐ RECOMENDADO

1. **Crie uma conta no GitHub** (se não tiver)
   - Acesse: https://github.com/signup

2. **Crie um novo repositório**
   - Clique em "New repository"
   - Dê um nome (ex: `mosaic-analyzer`)
   - Marque como "Public"
   - Clique em "Create repository"

3. **Faça upload dos arquivos**
   - Arraste e solte os arquivos `app.py` e `requirements.txt`
   - Clique em "Commit changes"

4. **Deploy no Streamlit Cloud**
   - Acesse: https://streamlit.io/cloud
   - Clique em "Sign up" e entre com sua conta GitHub
   - Clique em "New app"
   - Selecione seu repositório
   - Em "Main file path", digite: `app.py`
   - Clique em "Deploy!"

5. **Pronto!** Sua aplicação estará disponível em uma URL pública

### Opção 2: Render (GRÁTIS)

1. Acesse: https://render.com/
2. Crie uma conta
3. Clique em "New +" → "Web Service"
4. Conecte seu repositório GitHub
5. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
6. Clique em "Create Web Service"

### Opção 3: Heroku

1. Crie um arquivo `Procfile` (sem extensão) com o conteúdo:
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. Crie um arquivo `setup.sh`:
   ```bash
   mkdir -p ~/.streamlit/
   echo "[server]
   headless = true
   port = $PORT
   enableCORS = false
   " > ~/.streamlit/config.toml
   ```

3. Deploy no Heroku seguindo a documentação

## 📖 Como Usar a Aplicação

1. **Carregue os arquivos CSV**
   - Arquivo do dia atual (lado esquerdo)
   - Arquivo do dia anterior (lado direito)

2. **Configure as linhas de corte** (opcional)
   - **Velocity**: valor mínimo do dia anterior
   - **Temperature**: valor mínimo do dia anterior  
   - **Acceleration**: valor mínimo do dia anterior
   - **Porcentagem**: percentual mínimo de aumento (apenas variações positivas)

3. **Lógica dos filtros:**
   - Filtros básicos (Velocity/Temperature/Acceleration): **OU** - passa em pelo menos um
   - Filtro de porcentagem: **E** - deve passar sempre quando ativo

4. **Clique em "Processar Dados"**

5. **Visualize os resultados**
   - Tabela interativa com todas as métricas
   - Estatísticas resumidas mostrando quantos registros passaram em cada filtro
   - Links diretos para visualização no spot-viewer

6. **Baixe o Excel** com os resultados formatados

### 💡 Dica para Links
Para abrir os links sem sair da página atual:
- Use o **botão do meio do mouse** (scroll wheel)
- Ou **Ctrl + Shift + Clique** (Windows) / **Cmd + Shift + Clique** (Mac)

## 📊 O que a Aplicação Faz

- ✅ Filtra dados apenas da MOSAIC-UBERABA
- ✅ Compara métricas entre dois períodos
- ✅ Calcula variação percentual: ((dia atual / dia anterior) × 100) - 100
- ✅ Aplica filtros inteligentes (OU para métricas básicas, E para porcentagem)
- ✅ Gera tabela com:
  - **Máquina**, **Subconjunto**, **Criticidade**, **Ponto de Monitoramento**
  - **Laudo Atual** (Normal/Alerta/Intervenção)
  - **Valores Atuais** de Velocity, Temperature e Acceleration
  - **Variação %** para cada métrica
  - **Link** para spot-viewer
  - **Data da Última Sincronização** (formatada)
- ✅ Exporta resultados em Excel com:
  - Formatação automática de colunas
  - Células coloridas por status (Amarelo para Alerta, Vermelho para Intervenção)
- ✅ Estatísticas resumidas mostrando efetividade dos filtros

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+**
- **Streamlit** - Framework para criar aplicações web
- **Pandas** - Manipulação de dados

## 📝 Estrutura dos Arquivos

```
sentinela-mosaic/
├── app.py              # Aplicação principal Streamlit
├── requirements.txt    # Dependências Python
├── README.md          # Documentação
└── .gitignore         # Arquivos ignorados pelo Git
```

## ⚠️ Requisitos

- Python 3.8 ou superior
- Arquivos CSV no formato padrão (com as colunas esperadas)
- Conexão com internet (para deploy)

## 🆘 Problemas Comuns

### Erro ao instalar dependências
```bash
# Use pip3 em vez de pip
pip3 install -r requirements.txt
```

### Porta já em uso
```bash
# Especifique uma porta diferente
streamlit run app.py --server.port 8502
```

### Encoding de CSV
Se houver problemas com acentuação, abra o CSV no Excel e salve como "CSV UTF-8"

## 📧 Suporte

Para dúvidas ou problemas, verifique:
- Documentação do Streamlit: https://docs.streamlit.io/
- Fórum Streamlit: https://discuss.streamlit.io/
