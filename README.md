# Sistema de Gerenciamento de Alunos

Um sistema completo para gerenciar informações de alunos, desenvolvido em Python com Tkinter.

## 📋 Características

Este projeto demonstra:
- ✅ **Funções modulares** - Código organizado em módulos reutilizáveis
- ✅ **Leitura e escrita de arquivos** - Suporte para JSON e TXT
- ✅ **Interface gráfica** - GUI moderna com Tkinter
- ✅ **Operações de I/O** - Entrada e saída de dados
- ✅ **Validação de dados** - Verificação de entradas do usuário

## 📁 Estrutura do Projeto

```
trabfinal/
├── src/
│   ├── __init__.py       # Inicialização do pacote
│   ├── file_ops.py       # Operações com arquivos (JSON, TXT)
│   ├── utils.py          # Funções utilitárias
│   └── ui.py             # Interface gráfica Tkinter
├── data/
│   ├── students.json     # Dados dos alunos (gerado automaticamente)
│   └── sample.txt        # Arquivo de exemplo
├── tests/
│   └── (testes unitários)
├── main.py               # Ponto de entrada principal
├── python.py             # Ponto de entrada alternativo
└── README.md             # Este arquivo
```

## 🚀 Como Executar

### Opção 1: Usando main.py
```bash
cd trabfinal
python3 main.py
```

### Opção 2: Usando python.py
```bash
cd trabfinal
python3 python.py
```

## 💻 Funcionalidades

### Menu Arquivo
- **Salvar** - Salva os dados em JSON
- **Exportar TXT** - Exporta relatório em formato texto
- **Sair** - Fecha o aplicativo

### Menu Editar
- **Adicionar Aluno** - Cadastra novo aluno
- **Remover Aluno** - Remove aluno selecionado
- **Limpar Tudo** - Remove todos os alunos

### Menu Visualizar
- **Estatísticas** - Mostra estatísticas gerais
- **Atualizar** - Atualiza a lista

### Menu Ajuda
- **Sobre** - Informações do sistema

## 📊 Funcionalidades Principais

1. **Adicionar Alunos**
   - ID único do aluno
   - Nome completo
   - Nota (0-10)

2. **Editar Alunos**
   - Modificar nome e nota
   - ID não pode ser alterado

3. **Remover Alunos**
   - Remoção individual
   - Confirmação antes de excluir

4. **Buscar Alunos**
   - Busca por ID ou nome
   - Filtragem em tempo real

5. **Estatísticas**
   - Total de alunos
   - Média geral
   - Aprovados/Reprovados
   - Nota mais alta/baixa

6. **Exportar Dados**
   - Exportação em formato TXT
   - Relatório completo com estatísticas

## 🔧 Módulos

### file_ops.py
Funções para operações com arquivos:
- `read_text_file()` - Lê arquivo texto
- `write_text_file()` - Escreve arquivo texto
- `append_text_file()` - Adiciona ao arquivo
- `read_json_file()` - Lê arquivo JSON
- `write_json_file()` - Escreve arquivo JSON
- `file_exists()` - Verifica existência

### utils.py
Funções utilitárias:
- `validate_name()` - Valida nomes
- `validate_grade()` - Valida notas
- `calculate_average()` - Calcula média
- `format_student_info()` - Formata informações
- `get_status()` - Retorna status (Aprovado/Reprovado)
- `search_students()` - Busca alunos
- `sort_students_by_grade()` - Ordena por nota
- `get_current_timestamp()` - Data/hora atual

### ui.py
Interface gráfica:
- `StudentManagementApp` - Classe principal da aplicação
- Menu bar completo
- Formulários de entrada
- Lista com ordenação
- Busca em tempo real

## 📝 Requisitos

- Python 3.6 ou superior
- Tkinter (incluído no Python)

## 🎯 Conceitos Demonstrados

### 1. Funções
- Funções modulares e reutilizáveis
- Parâmetros e retornos
- Docstrings

### 2. Arquivos
- Leitura/escrita JSON
- Leitura/escrita TXT
- Tratamento de erros

### 3. Modularização
- Separação de responsabilidades
- Importação de módulos
- Organização de código

### 4. I/O
- Entrada de dados via GUI
- Validação de entradas
- Feedback ao usuário

### 5. Tkinter
- Janelas e diálogos
- Menu bar
- Treeview
- Eventos
- Layout management

## 📖 Exemplo de Uso

1. Execute o programa
2. Use o botão "Adicionar Aluno" ou menu "Editar > Adicionar Aluno"
3. Preencha ID, Nome e Nota
4. A lista é atualizada automaticamente
5. Use a busca para filtrar alunos
6. Clique em "Salvar" para persistir os dados
7. Use "Arquivo > Exportar TXT" para gerar relatório

## 🎓 Autor

Projeto educacional desenvolvido para demonstrar conceitos de programação em Python.

## 📄 Licença

Projeto educacional - livre para uso e modificação.
