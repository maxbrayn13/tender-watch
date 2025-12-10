# 📋 ПОШАГОВАЯ ИНСТРУКЦИЯ ДЛЯ ДЕПЛОЯ

## ✅ ШАГ 1: СКОПИРУЙТЕ ВСЕ ФАЙЛЫ

Скопируйте все файлы из папки в вашу папку:
`D:\Крипта\batai\Tender parsing\Тест Китай\Tender Parsing\tender-watch`

**Должны быть файлы:**
- ✅ app.py
- ✅ requirements.txt
- ✅ Procfile
- ✅ create_demo_db.py
- ✅ goszakup_lots.db
- ✅ .gitignore
- ✅ README.md
- ✅ templates/index.html

---

## ✅ ШАГ 2: ИНИЦИАЛИЗИРУЙТЕ GIT

Откройте PowerShell в папке проекта:

```powershell
# Перейдите в папку
cd "D:\Крипта\batai\Tender parsing\Тест Китай\Tender Parsing\tender-watch"

# Проверьте что файлы на месте
dir

# Настройте Git (один раз)
git config --global user.email "maxbrayn13@gmail.com"
git config --global user.name "maxbrayn13"

# Инициализируйте Git
git init

# Добавьте все файлы
git add .

# Сделайте коммит
git commit -m "Initial commit"
```

**Результат должен быть:**
```
[main (root-commit) abc1234] Initial commit
 8 files changed, XXX insertions(+)
 create mode 100644 app.py
 create mode 100644 requirements.txt
 ...
```

---

## ✅ ШАГ 3: СОЗДАЙТЕ РЕПОЗИТОРИЙ НА GITHUB

1. Откройте браузер: **https://github.com/new**

2. Заполните форму:
   - **Repository name:** `tender-watch`
   - **Description:** "Tender monitoring web app"
   - **Public** (выберите)
   - ❌ **НЕ СТАВЬТЕ ГАЛОЧКИ** на README, .gitignore, license

3. Нажмите **Create repository**

4. GitHub покажет инструкции - **НЕ ЗАКРЫВАЙТЕ ЭТУ СТРАНИЦУ!**

---

## ✅ ШАГ 4: СОЗДАЙТЕ PERSONAL ACCESS TOKEN

GitHub больше не принимает пароль! Нужен токен:

1. Откройте: **https://github.com/settings/tokens**

2. Нажмите **Generate new token** → **Generate new token (classic)**

3. Заполните:
   - **Note:** `Railway deployment`
   - **Expiration:** `90 days`
   - **Scopes:** ✅ Поставьте галочку на **`repo`** (полный доступ)

4. Нажмите **Generate token**

5. **СКОПИРУЙТЕ ТОКЕН!** Формат: `ghp_xxxxxxxxxxxxxxxxxxxx`
   ⚠️ Он больше не покажется! Сохраните в блокнот!

---

## ✅ ШАГ 5: ОТПРАВЬТЕ КОД НА GITHUB

В PowerShell (в папке проекта):

```powershell
# Подключите удаленный репозиторий
# Замените maxbrayn13 на ваш GitHub username (если другой)
git remote add origin https://github.com/maxbrayn13/tender-watch.git

# Переименуйте ветку в main
git branch -M main

# Отправьте код
git push -u origin main
```

**Git попросит авторизацию:**
```
Username: maxbrayn13
Password: [ВСТАВЬТЕ ТОКЕН ghp_xxxxx]
```

⚠️ **ВАЖНО:** При вводе пароля используйте **ТОКЕН**, а не пароль GitHub!

**Результат:**
```
Enumerating objects: 10, done.
Counting objects: 100% (10/10), done.
...
To https://github.com/maxbrayn13/tender-watch.git
 * [new branch]      main -> main
```

---

## ✅ ШАГ 6: ПРОВЕРЬТЕ НА GITHUB

Откройте: **https://github.com/maxbrayn13/tender-watch**

Вы должны увидеть все 8 файлов! 🎉

---

## ✅ ШАГ 7: ДЕПЛОЙ НА RAILWAY

1. Вернитесь в Railway (вкладка браузера)

2. Нажмите **GitHub Repository**

3. Railway покажет список репозиториев

4. Выберите **tender-watch**

5. Railway начнет деплой! (2-5 минут)

**Следите за процессом:**
- Перейдите в **Deployments**
- Смотрите логи (View Logs)
- Ждите статус: ✅ **Success**

---

## ✅ ШАГ 8: ПОЛУЧИТЕ URL САЙТА

1. В Railway перейдите в **Settings** вашего сервиса

2. Раздел **Domains** (Networking)

3. Нажмите **Generate Domain**

4. Скопируйте URL: `https://tender-watch-production.up.railway.app`

---

## ✅ ШАГ 9: ОТКРОЙТЕ САЙТ!

Вставьте URL в браузер и откройте!

**Вы должны увидеть:**
- 📊 Статистику (15 лотов)
- 🎨 Красивый дизайн (фиолетовый градиент)
- 📋 Таблицу с тендерами
- 🔍 Фильтры

**🎉 ПОЗДРАВЛЯЮ! Сайт работает!**

---

## 🔄 ОБНОВЛЕНИЕ ДАННЫХ (В БУДУЩЕМ)

Когда захотите обновить данные:

```powershell
# 1. Замените базу данных
copy "путь\к\новой\goszakup_lots.db" .

# 2. Закоммитьте изменения
git add goszakup_lots.db
git commit -m "Update database"

# 3. Отправьте на GitHub
git push

# 4. Railway автоматически обновит сайт!
```

---

## 🐛 ЕСЛИ ЧТО-ТО НЕ РАБОТАЕТ

### Проблема: "git is not recognized"
**Решение:** Установите Git с https://git-scm.com/download/win

### Проблема: "remote origin already exists"
**Решение:**
```powershell
git remote remove origin
git remote add origin https://github.com/maxbrayn13/tender-watch.git
```

### Проблема: "Support for password authentication was removed"
**Решение:** Используйте Personal Access Token вместо пароля (Шаг 4)

### Проблема: Сайт показывает ошибку
**Решение:**
1. Откройте Railway → Deployments → View Logs
2. Найдите ошибку
3. Обычно это:
   - База данных не найдена → убедитесь что goszakup_lots.db в репо
   - Ошибка модуля → проверьте requirements.txt

### Проблема: Сайт засыпает
**Решение:** Это нормально для бесплатных сервисов (Render). Railway не засыпает.

---

## 💰 СТОИМОСТЬ

- **Railway:** $5 бесплатных кредитов каждый месяц
- **GitHub:** Бесплатно
- **Домен:** Бесплатный поддомен .railway.app

**ИТОГО: $0/месяц** (пока хватает $5 кредитов)

---

## 📞 ПОДДЕРЖКА

**Если застряли на каком-то шаге:**
1. Скопируйте текст ошибки
2. Отправьте мне
3. Я помогу решить!

---

## ✅ ЧЕКЛИСТ

- [ ] Скопировал все файлы в папку
- [ ] Настроил Git (user.email, user.name)
- [ ] Создал репозиторий на GitHub
- [ ] Создал Personal Access Token
- [ ] Отправил код на GitHub (git push)
- [ ] Проверил что файлы на GitHub
- [ ] Выбрал репозиторий в Railway
- [ ] Railway закончил деплой (Success)
- [ ] Сгенерировал домен в Railway
- [ ] Открыл сайт - РАБОТАЕТ! 🎉

---

**ВРЕМЯ ВЫПОЛНЕНИЯ: 15-20 минут**

**УДАЧИ! 🚀**
