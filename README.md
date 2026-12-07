# 🎯 RadarVagas

**Um sistema de gerenciamento e organização de oportunidades profissionais desenvolvido em Python.**

O RadarVagas é um projeto independente que tem como objetivo facilitar a organização, pesquisa e filtragem de oportunidades de emprego e estágio na área de tecnologia.

A proposta é evoluir gradualmente para uma plataforma capaz de localizar oportunidades em diferentes fontes, analisar sua compatibilidade com o perfil profissional do usuário e auxiliar no acompanhamento de candidaturas.

> **Versão atual: 0.1**

## 💡 Sobre o projeto

Encontrar oportunidades profissionais pode ser um processo trabalhoso, principalmente quando é necessário acompanhar diferentes plataformas e comparar requisitos, modalidades e benefícios.

O RadarVagas nasceu com a proposta de centralizar essas informações em um único lugar, tornando a busca por oportunidades mais organizada e eficiente.

O projeto está sendo desenvolvido em etapas, começando por um sistema de gerenciamento de vagas e evoluindo futuramente para funcionalidades de automação e análise de compatibilidade.

## 🚀 Funcionalidades atuais

Na versão 0.1, o sistema funciona pelo terminal e permite:

- [x] Cadastrar oportunidades profissionais.
- [x] Listar vagas cadastradas.
- [x] Pesquisar oportunidades por palavras-chave.
- [x] Pesquisar considerando variações de termos e acentuação.
- [x] Filtrar vagas por tipo de oportunidade.
- [x] Filtrar por modalidade de trabalho.
- [x] Filtrar por localização.
- [x] Combinar diferentes filtros.
- [x] Excluir oportunidades cadastradas.
- [x] Armazenar informações utilizando SQLite.
- [x] Validar campos obrigatórios, datas e valores salariais.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| SQLite | Armazenamento de dados |
| SQL | Consultas e manipulação do banco de dados |
| Git e GitHub | Versionamento e hospedagem do projeto |

O projeto utiliza bibliotecas da própria linguagem Python nesta versão, sem necessidade de instalar dependências externas.

## 📁 Estrutura do projeto

```text
RadarVagas/
│
├── radar_vagas/
│   ├── __init__.py
│   ├── cadastro.py
│   └── banco.py
│
├── data/
│   └── radarvagas.db
│
├── tests/
│
├── main.py
├── versao.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Organização dos arquivos

- `main.py`: inicialização e menu principal do sistema.
- `cadastro.py`: cadastro, listagem, pesquisa, filtros e exclusão de oportunidades.
- `banco.py`: conexão com SQLite e operações no banco de dados.
- `versao.py`: identificação da versão atual.
- `data/`: armazenamento do banco de dados.
- `tests/`: espaço destinado aos testes automatizados.

## ⚙️ Como executar

### Pré-requisitos

- Python 3 instalado.
- Git instalado, caso queira clonar o repositório.

### 1. Clone o repositório

```bash
git clone https://github.com/Danid-Soares/RadarVagas.git
```

### 2. Entre na pasta do projeto

```bash
cd RadarVagas
```

### 3. Execute o sistema

```bash
python main.py
```

O banco de dados será criado automaticamente na inicialização, caso ainda não exista.

## 🗺️ Próximas etapas

O RadarVagas está em desenvolvimento e possui um planejamento de evolução:

| Versão | Objetivo |
|---|---|
| 0.1 | Gerenciamento básico de oportunidades |
| 0.2 | Atualização de vagas e melhorias nas validações |
| 0.3 | Cadastro de perfil profissional |
| 0.4 | Sistema de pontuação de compatibilidade |
| 0.5 | Busca automatizada em fontes permitidas |
| 0.6 | Acompanhamento de candidaturas |
| 0.7 | Desenvolvimento de API com FastAPI |
| 0.8 | Interface web com React |
| 0.9 | Testes, segurança e documentação |
| 1.0 | Primeira versão estável |

## 🎯 Objetivo de longo prazo

A visão do RadarVagas é construir uma ferramenta que ajude profissionais em início de carreira a encontrar oportunidades alinhadas às suas habilidades e objetivos.

Entre as funcionalidades planejadas estão:

- Busca automatizada em plataformas e páginas de carreira que permitam esse acesso.
- Personalização do perfil profissional.
- Análise de compatibilidade entre perfil e requisitos das vagas.
- Identificação de oportunidades relevantes.
- Acompanhamento de candidaturas.
- Notificações sobre novas oportunidades.

## 👨‍💻 Desenvolvimento

Projeto desenvolvido como iniciativa independente para aplicar e aprofundar conhecimentos em programação, desenvolvimento de software, bancos de dados e automação.

**RadarVagas | Em desenvolvimento.**
