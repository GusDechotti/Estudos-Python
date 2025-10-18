# Kambam Board API

Uma API REST simples para um quadro Kanban construída com Django REST Framework para estudar Python e seus frameworks.

## 🛠 Tecnologias

- Python 3.13
- Django 5.2
- Django REST Framework

## 📋 Funcionalidades

- CRUD completo de tasks
- Organização em colunas (TODO, DOING, DONE)

## 🚀 Como executar

1. Clone o repositório
2. Instale as dependências:
```bash
pip install django djangorestframework
```

3. Execute as migrações:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Inicie o servidor:
```bash
python manage.py runserver
```

## 🔗 Endpoints da API

- `GET /api/tasks/` - Lista todas as tasks
- `POST /api/tasks/` - Cria uma nova task
- `GET /api/tasks/{id}/` - Obtém uma task específica
- `PUT /api/tasks/{id}/` - Atualiza uma task
- `DELETE /api/tasks/{id}/` - Remove uma task

### Exemplo de Payload (POST/PUT)

```json
{
    "title": "Implementar Frontend",
    "description": "Criar interface usando React",
    "column": "TODO"
}
```

## 🔜 Próximos Passos

- [ ] Implementar frontend (React/Next.js)
- [ ] Adicionar autenticação
- [ ] Validações customizadas
- [ ] Tratamento de erros
- [ ] Documentação com Swagger/OpenAPI
