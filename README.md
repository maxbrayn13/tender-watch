# 🎯 TenderWatch - Мониторинг Тендеров

Веб-приложение для мониторинга государственных тендеров с анализом рыночных цен.

## 🚀 Быстрый Старт

### 1. Локальный запуск

```bash
# Создайте демо базу данных
python create_demo_db.py

# Установите зависимости
pip install -r requirements.txt

# Запустите приложение
python app.py
```

Откройте: http://localhost:5000

### 2. Деплой на Railway

```bash
# 1. Создайте базу данных
python create_demo_db.py

# 2. Инициализируйте Git
git init
git add .
git commit -m "Initial commit"

# 3. Создайте репозиторий на GitHub
# Откройте: https://github.com/new
# Создайте репозиторий: tender-watch

# 4. Отправьте код на GitHub
git remote add origin https://github.com/YOUR-USERNAME/tender-watch.git
git branch -M main
git push -u origin main

# 5. В Railway:
# - New Project → GitHub Repository
# - Выберите tender-watch
# - Railway автоматически деплоит!
```

### 3. Получите URL

В Railway:
1. Settings → Generate Domain
2. Ваш сайт: https://yourapp.up.railway.app

## 📁 Структура Проекта

```
tender-watch/
├── app.py                 # Flask приложение
├── requirements.txt       # Зависимости
├── Procfile              # Конфигурация для Railway
├── create_demo_db.py     # Создание демо БД
├── goszakup_lots.db      # База данных SQLite
├── templates/
│   └── index.html        # Фронтенд
└── README.md
```

## 🔧 Технологии

- **Backend:** Python 3.11, Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Hosting:** Railway / Render

## 📊 API Endpoints

- `GET /` - Главная страница
- `GET /api/lots` - Список лотов (с фильтрами, пагинацией)
- `GET /api/lot/<id>` - Детали лота
- `GET /api/stats` - Статистика
- `GET /api/health` - Health check

## 💡 Возможности

✅ Просмотр лотов с фильтрами
✅ Сравнение цен тендера и рынка
✅ Расчет маржи
✅ Категории товаров
✅ Поиск по названию
✅ Пагинация
✅ Адаптивный дизайн

## 🔄 Обновление Данных

```bash
# 1. Запустите ваши парсеры
python test1-2.py  # Сбор тендеров
python test2-2.py  # Поиск цен

# 2. Обновите БД на GitHub
git add goszakup_lots.db
git commit -m "Update database"
git push

# 3. Railway автоматически обновит сайт!
```

## 📝 Переменные Окружения

Railway автоматически устанавливает:
- `PORT` - порт приложения (автоматически)
- `DB_PATH` - путь к БД (по умолчанию: goszakup_lots.db)

## 🆓 Стоимость

- **Railway:** $5 бесплатных кредитов/месяц
- **Render:** $0 навсегда (засыпает через 15 мин)
- **База:** SQLite (бесплатно)

## 🤝 Поддержка

Если возникли проблемы:
1. Проверьте логи в Railway: Deployments → View Logs
2. Убедитесь что goszakup_lots.db в репозитории
3. Проверьте что все зависимости в requirements.txt

## 📄 Лицензия

MIT License
