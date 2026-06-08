# Biblioteca de Filmes

API desenvolvida em Django para gerenciamento de filmes.

# Funcionalidades

Cadastro de filmes
Listagem de filmes
Busca de filmes por ID


# Biblioteca de Filmes

Projeto em Django para cadastro e gerenciamento de filmes, com painel administrativo.

# Como executar o projeto

# 1. Clonar o repositório
git clone <URL-DO-REPOSITORIO>
cd biblioteca_filmes_prova

# 2. Criar ambiente virtual
python -m venv venv

# 3. Ativar o ambiente virtual

Windows:
venv\Scripts\activate

Linux / Mac:
source venv/bin/activate

# 4. Instalar dependências
pip install django

Se tiver requirements.txt:
pip install -r requirements.txt

# 5. Rodar migrações
python manage.py makemigrations
python manage.py migrate

# 6. Criar usuário admin
python manage.py createsuperuser

# 7. Rodar servidor
python manage.py runserver

#  Funcionalidades
Cadastro de filmes
Listagem de filmes
Edição e remoção via admin
Painel administrativo Django

# Acesso ao admin
URL: http://127.0.0.1:8000/admin  
Login: usuário criado no createsuperuser

# Tecnologias usadas
Python
Django
SQLite (padrão do Django)
