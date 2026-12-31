<div align="center">
  <a href="https://github.com/dyastrebov-lab/lab05">
    <img src="https://socialify.git.ci/dyastrebov-lab/lab05/image?language=1&owner=1&name=1&stargazers=1&theme=Light" alt="lab05" width="640" />
  </a>
</div>

<div align="center">

![Last commit](https://img.shields.io/github/last-commit/dyastrebov-lab/lab05)
![Repo Size](https://img.shields.io/github/repo-size/dyastrebov-lab/lab05)
![License](https://img.shields.io/github/license/dyastrebov-lab/lab05)
![Python](https://img.shields.io/static/v1?logo=python&logoColor=fff&label=&message=Python&color=363939&style=flat)
![Git](https://img.shields.io/static/v1?logo=git&logoColor=fff&label=&message=Git&color=363939&style=flat)
![GnuPG](https://img.shields.io/static/v1?logo=gnuprivacyguard&logoColor=fff&label=&message=GnuPG&color=363939&style=flat)

</div>

В работе рассмотрена работа с Docker и Docker Compose  в контексте application security. 

**Что отработано:** Docker, Docker Compose 

**Стек:** Git, GitHub CLI, GnuPG, Docker, Docker Compose 

***

### Требования

- git 2.53.0
- gh 2.46.0
- gpg (GnuPG) 2.4.8
- Docker version 29.1.3, build 29.1.3-0ubuntu4.1
- Docker Compose version 2.40.3+ds1-0ubuntu1
- docker-buildx 0.30.1

### Установка

```bash
git clone git@github.com:dyastrebov-lab/lab05.git
cd lab05
docker compose up --build
```


***

### Структура

```
lab05
├── client
│   ├── client.py
│   ├── Dockerfile
│   └── requirements.txt
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── docker-compose.yml
├── .gitignore
├── LICENSE.md
├── NOTICE.md
├── SECURITY.md
├── server
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
└── source
    ├── Dockerfile
    ├── .dockerignore
    ├── hello.py
    ├── requirements.txt
    └── typersteel.py
```
***

### Соответствие требованиям

- Все коммиты подписаны GPG (`git commit -S`), на GitHub - статус **Verified**
- Вся работа ведётся в ветке `develop`
- История разбита на атомарные коммиты
- Изменения вливаются через Pull Request: `develop → main`
- Все операции выполнены из терминала, включая работу с GitHub через `gh`
- Репозиторий содержит `.gitignore`, `LICENSE.md`, `NOTICE.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`

***

### Лицензия

Apache License 2.0 — см. [LICENSE.md](./LICENSE.md) и [NOTICE.md](./NOTICE.md).



