# 🚀 Guia de Commit no Git - Sentinela MOSAIC

## Primeira vez configurando Git? Configure seu nome e email:

```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@example.com"
```

## Passo a Passo para fazer o Commit

### 1️⃣ Abra o terminal na pasta do projeto
```bash
cd "C:\Users\thiago.amaral\Sentinela Mosaic"
```

### 2️⃣ Inicialize o repositório Git (apenas na primeira vez)
```bash
git init
```

### 3️⃣ Adicione todos os arquivos
```bash
git add .
```

### 4️⃣ Verifique o que será commitado
```bash
git status
```

Você deve ver:
- app.py
- requirements.txt
- README.md
- .gitignore

### 5️⃣ Faça o commit
```bash
git commit -m "feat: implementação inicial do Sentinela MOSAIC

- Sistema de análise comparativa de dados de vibração
- Filtros inteligentes com lógica OU e E
- Export para Excel com formatação automática
- Visualização com cores por status
- Estatísticas resumidas de filtros"
```

### 6️⃣ Crie um repositório no GitHub

1. Acesse: https://github.com/new
2. Nome do repositório: `sentinela-mosaic`
3. Descrição: `Sistema de análise comparativa de dados de vibração MOSAIC-UBERABA`
4. Marque como **Private** (se quiser manter privado)
5. **NÃO** marque "Initialize this repository with a README"
6. Clique em "Create repository"

### 7️⃣ Conecte seu repositório local ao GitHub

```bash
git remote add origin https://github.com/SEU_USUARIO/sentinela-mosaic.git
```

(Substitua SEU_USUARIO pelo seu nome de usuário do GitHub)

### 8️⃣ Renomeie a branch para main (se necessário)
```bash
git branch -M main
```

### 9️⃣ Envie o código para o GitHub
```bash
git push -u origin main
```

**Nota:** O GitHub vai pedir suas credenciais. Se pedir senha, use um **Personal Access Token** em vez da senha da conta.

### 🔑 Como criar um Personal Access Token (se necessário):

1. Acesse: https://github.com/settings/tokens
2. Clique em "Generate new token" → "Generate new token (classic)"
3. Dê um nome: "Sentinela MOSAIC"
4. Selecione: `repo` (full control of private repositories)
5. Clique em "Generate token"
6. **Copie o token** (você só verá uma vez!)
7. Use esse token como senha quando o Git pedir

---

## 📝 Comandos Úteis para o Futuro

### Adicionar mudanças e fazer commit:
```bash
git add .
git commit -m "feat: descrição da mudança"
git push
```

### Ver histórico de commits:
```bash
git log --oneline
```

### Ver diferenças antes de commitar:
```bash
git diff
```

### Desfazer mudanças não commitadas:
```bash
git checkout -- nome_do_arquivo.py
```

### Criar uma nova branch:
```bash
git checkout -b nome-da-branch
```

### Voltar para a branch main:
```bash
git checkout main
```

---

## 🎯 Padrões de Mensagens de Commit

Use prefixos para organizar seus commits:

- `feat:` - Nova funcionalidade
- `fix:` - Correção de bug
- `docs:` - Atualização de documentação
- `style:` - Formatação, não muda lógica
- `refactor:` - Refatoração de código
- `test:` - Adição ou correção de testes
- `chore:` - Tarefas de manutenção

**Exemplos:**
```bash
git commit -m "feat: adicionar filtro de porcentagem positiva"
git commit -m "fix: corrigir coloração de células no Excel"
git commit -m "docs: atualizar instruções de instalação"
```

---

## 🆘 Problemas Comuns

### Erro: "fatal: not a git repository"
```bash
git init
```

### Erro ao fazer push (rejected)
```bash
git pull origin main --rebase
git push origin main
```

### Esqueceu de adicionar arquivo
```bash
git add arquivo_esquecido.py
git commit --amend --no-edit
git push --force
```

---

## ✅ Checklist Final

- [ ] Todos os arquivos estão na pasta do projeto
- [ ] Arquivo .gitignore criado
- [ ] README.md atualizado
- [ ] Git inicializado (`git init`)
- [ ] Arquivos adicionados (`git add .`)
- [ ] Commit feito (`git commit -m "..."`)
- [ ] Repositório criado no GitHub
- [ ] Remote configurado (`git remote add origin ...`)
- [ ] Código enviado (`git push -u origin main`)

---

Pronto! Seu código está no GitHub! 🎉
