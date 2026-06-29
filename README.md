# 🏛️ Sistema de Gerenciamento - Tabernáculo da Fé São Mateus

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.1-lightgrey?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5\&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3\&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Aplicação web desenvolvida em **Python** utilizando o framework **Flask**, criada para auxiliar na administração da **Igreja Tabernáculo da Fé São Mateus**.

O sistema possui uma área pública para visitantes e um painel administrativo protegido por autenticação, permitindo o gerenciamento de pedidos de oração, mensagens de contato e avisos da igreja.

---

# 📖 Sobre o Projeto

Este projeto foi desenvolvido com o objetivo de aplicar conhecimentos em desenvolvimento web utilizando Python e Flask em um cenário real.

Durante o desenvolvimento foram aplicados conceitos de:

* Arquitetura MVC
* Templates com Jinja2
* Banco de dados SQLite
* Autenticação de usuários
* Controle de sessões
* Organização de código
* Boas práticas de desenvolvimento
* Segurança em aplicações web

Além de atender às necessidades da igreja, o projeto também faz parte do meu portfólio como desenvolvedor Backend Python.

---

# ✨ Funcionalidades

## 🌐 Área Pública

* 🏠 Página Inicial
* 📖 História da Igreja
* 📚 Doutrina
* 📞 Página de Contato
* 🙏 Pedido de Oração
* 📍 Localização da Igreja via Google Maps

---

## 🔐 Área Administrativa

* Login seguro
* Logout
* Painel Administrativo
* Visualização dos pedidos de oração
* Gerenciamento das mensagens de contato
* Gerenciamento de avisos
* Sessão protegida

---

# 🔒 Recursos de Segurança

* Senhas armazenadas com Hash (`Werkzeug`)
* Proteção das rotas administrativas
* Controle de sessão
* Limite de tentativas de login por IP
* Consultas SQL parametrizadas (Proteção contra SQL Injection)

---

# 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade     |
| ---------- | -------------- |
| Python     | Backend        |
| Flask      | Framework Web  |
| SQLite     | Banco de Dados |
| HTML5      | Estrutura      |
| CSS3       | Estilização    |
| Jinja2     | Templates      |
| Werkzeug   | Segurança      |

---

# 📂 Estrutura do Projeto

```text
tabernaculo-da-fe/
│
├── app.py
├── create_admin.py
├── create_db.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── assets/
│
├── database/
│
├── static/
│   ├── css/
│   └── images/
│
└── templates/
```

---

# 🚀 Como Executar o Projeto

### Clone o repositório

```bash
git clone https://github.com/estevaohp/tabernaculo-da-fe.git
```

### Entre na pasta

```bash
cd tabernaculo-da-fe
```

### Crie um ambiente virtual

```bash
python -m venv venv
```

### Ative o ambiente virtual

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

### Instale as dependências

```bash
pip install -r requirements.txt
```

### Execute a aplicação

```bash
python app.py
```

---

# 📸 Capturas de Tela

## 🏠 Página Inicial

![Página Inicial](assets/home.png)
![Página Inicial](assets/box.png)
![Página Inicial](assets/cards.png)
![Página Inicial](assets/pedido-oracao.png)
---

## 📖 História

![Página Inicial](assets/historico.png)

---

## 📚 Doutrina

![Página Inicial](assets/doutrina.png)

---

## 📞 Contato

![Página Inicial](assets/contato.png)

---

## 🔐 Login Administrativo

![Página Inicial](assets/login_administrativo.png)

---

## 📊 Painel Administrativo

![Página Inicial](assets/painel_administrativo.png)

---

## 🙏 Pedidos de Oração

![Página Inicial](assets/pedidos_oracao.png)

---

## 📩 Mensagens de Contato

![Página Inicial](assets/mensagens_contato.png)

---

## 📢 Avisos

![Página Inicial](assets/avisos_igreja.png)

---

# 💡 Motivação

Este projeto nasceu com o objetivo de aplicar, na prática, conhecimentos adquiridos em Python, Flask e desenvolvimento web.

Além de representar uma solução para uma necessidade real, ele marca um importante passo na construção do meu portfólio como desenvolvedor Backend.

---

# 🔮 Melhorias Futuras

* Cadastro de membros
* Upload de imagens
* Dashboard com estatísticas
* Recuperação de senha
* Controle de permissões por usuário
* API REST
* PostgreSQL
* Docker
* Deploy em nuvem
* Testes automatizados

---

# 👨‍💻 Autor

**Estevão Henrique**

🎓 Estudante de Análise e Desenvolvimento de Sistemas

💻 Focado em Desenvolvimento Backend com Python

GitHub:
https://github.com/estevaohp

---

# 📄 Licença

Este projeto está licenciado sob a licença **MIT**.

Consulte o arquivo **LICENSE** para mais informações.
