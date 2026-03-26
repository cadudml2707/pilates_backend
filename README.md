# 🧘🏻‍♂️ Bem-vindo ao Pilates Backend API 

Este é o repositório oficial da API de gerenciamento de estúdio de Pilates! Aqui, você encontra toda a estrutura de backend responsável pelo cadastro de pacientes, controle de agendas, gestão de atendimentos e permissões de usuários. 😊

## 🤖 Tecnologias Utilizadas:

<img width="30" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/python/python-original.svg" /> <img width="30" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/django/django-plain.svg" /> <img width="30" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/postgresql/postgresql-original.svg" /> <img width="30" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/docker/docker-original.svg" /> <img width="30" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/vscode/vscode-original.svg" /> <img width="30" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/git/git-original.svg" />

* Backend Framework:
  * Python
  * Django
  * Django Rest Framework (DRF)
  * Swagger / drf-yasg (Documentação)
* Banco de Dados:
  * PostgreSQL
* Infraestrutura:
  * Docker
  * Docker Compose
* Controle de Versão e IDE:
  * Git
  * VS Code

## 📋 Pré-requisitos

Antes de começar, você vai precisar ter as seguintes ferramentas instaladas na sua máquina:
* [Git](https://git-scm.com)
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) (ou Docker Compose via terminal)

## 🖥️ Como rodar o projeto localmente:

Clone o repositório pelo terminal com o seguinte comando: 

```bash
git clone https://github.com/cadudml2707/pilates_backend.git
```

Acesse a pasta principal do projeto:

```bash
cd pilates_backend
```

Configure as variáveis de ambiente baseadas no exemplo. Crie um arquivo chamado `.env` e preencha as credenciais como no seu `.env.example`:
*(O DB_HOST deve ser obrigatoriamente "db" para funcionar via Docker)*

```bash
# Exemplo do conteúdo do .env
DB_NAME=pilates_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432
```

Quando o arquivo `.env` estiver salvo, inicialize toda a orquestra pela primeira vez (o Docker baixará as imagens e instalará tudo do seu `requirements.txt`):

```bash
docker compose up -d --build
```

Com o banco e a API ligados, mande o comando de migração para que o Django crie as tabelas lá dentro do Postgres (necessário apenas na primeira instalação ou quando houver mudanças no banco):

```bash
docker compose exec backend python manage.py migrate
```

(Opcional) Para acessar o painel de administrador, crie um superusuário:
```bash
docker compose exec backend python manage.py createsuperuser
```

**Pronto! A mágica aconteceu!** 🎉

Agora o sistema de backend está rodando em sua máquina nas seguintes rotas:
* 📖 Documentação Swagger: **[http://localhost:8000/swagger/](http://localhost:8000/swagger/)**
* 👑 Painel de Admin: **[http://localhost:8000/admin/](http://localhost:8000/admin/)**

## 👨🏻‍💻 Nota do Desenvolvedor

Muito obrigado pelo interesse no meu projeto! Este é apenas um de diversos sistemas que desenvolvi, focado em trazer uma arquitetura limpa e escalável para backends reais. Fique a vontade para olhar o meu perfil no GitHub e LinkedIn.
