import sqlite3
import random
from datetime import datetime

# Создание базы данных
conn = sqlite3.connect('goszakup_lots.db')
cursor = conn.cursor()

# Создание таблиц
cursor.execute('''
CREATE TABLE IF NOT EXISTS lots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lot_number TEXT,
    announce_id TEXT,
    lot_url TEXT,
    original_name TEXT,
    simplified_name TEXT,
    chinese_name TEXT,
    category TEXT,
    tender_price REAL,
    quantity REAL,
    total_price REAL,
    unit TEXT,
    customer TEXT,
    is_service INTEGER DEFAULT 0,
    suitable_for_china INTEGER DEFAULT 0,
    status TEXT DEFAULT 'active',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS search_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lot_id INTEGER,
    product_title TEXT,
    product_url TEXT,
    product_price REAL,
    marketplace TEXT,
    search_method TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (lot_id) REFERENCES lots (id)
)
''')

# Демо данные
categories = [
    'Электроника', 'Канцтовары', 'Мебель', 'Текстиль', 
    'Бытовая техника', 'Инструменты', 'Строительные материалы',
    'Посуда', 'Одежда', 'Автотовары'
]

products = [
    ('Ноутбук Dell Latitude', 'Электроника', 450000, 'шт', True),
    ('Бумага офисная A4', 'Канцтовары', 1500, 'уп', True),
    ('Стол офисный', 'Мебель', 35000, 'шт', True),
    ('Принтер HP LaserJet', 'Электроника', 120000, 'шт', True),
    ('Стул офисный', 'Мебель', 18000, 'шт', True),
    ('Монитор Samsung 24"', 'Электроника', 85000, 'шт', True),
    ('Папка-регистратор', 'Канцтовары', 350, 'шт', True),
    ('Шкаф для документов', 'Мебель', 45000, 'шт', True),
    ('Калькулятор Citizen', 'Канцтовары', 2500, 'шт', True),
    ('Клавиатура Logitech', 'Электроника', 5500, 'шт', True),
    ('Мышь компьютерная', 'Электроника', 2000, 'шт', True),
    ('Ручки шариковые', 'Канцтовары', 25, 'шт', True),
    ('Тетради 48 листов', 'Канцтовары', 150, 'шт', True),
    ('Степлер металлический', 'Канцтовары', 800, 'шт', True),
    ('Лампа настольная LED', 'Электроника', 4500, 'шт', True),
]

marketplaces_kz = ['Kaspi.kz', 'Wildberries.kz', 'Ozon.kz', 'Satu.kz']
marketplaces_cn = ['1688.com', 'Taobao', 'Temu']

print("Создание демо базы данных...")

# Создание лотов
for i, (name, category, base_price, unit, china_suitable) in enumerate(products, 1):
    tender_price = base_price * random.uniform(1.1, 1.3)  # Тендерная цена выше на 10-30%
    quantity = random.randint(5, 50)
    
    cursor.execute('''
        INSERT INTO lots (
            lot_number, announce_id, lot_url, original_name, simplified_name,
            category, tender_price, quantity, total_price, unit, customer,
            is_service, suitable_for_china
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        f'ЛОТ-2024-{i:04d}',
        f'АНН-{random.randint(10000, 99999)}',
        f'https://goszakup.gov.kz/ru/announce/index/{random.randint(100000, 999999)}',
        name,
        name,
        category,
        tender_price,
        quantity,
        tender_price * quantity,
        unit,
        f'Заказчик {random.randint(1, 20)}',
        0,
        1 if china_suitable else 0
    ))
    
    lot_id = cursor.lastrowid
    
    # Добавление результатов поиска (2-5 на лот)
    num_results = random.randint(2, 5)
    
    for j in range(num_results):
        # Случайный маркетплейс
        if random.random() < 0.7:  # 70% казахстанские
            marketplace = random.choice(marketplaces_kz)
        else:  # 30% китайские
            marketplace = random.choice(marketplaces_cn)
        
        # Цена на маркетплейсе (70-95% от базовой цены)
        market_price = base_price * random.uniform(0.7, 0.95)
        
        cursor.execute('''
            INSERT INTO search_results (
                lot_id, product_title, product_url, product_price,
                marketplace, search_method
            ) VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            lot_id,
            f'{name} - вариант {j+1}',
            f'https://{marketplace.lower().replace(" ", "")}/product/{random.randint(100000, 999999)}',
            market_price,
            marketplace,
            'auto'
        ))

conn.commit()

# Статистика
stats = cursor.execute('SELECT COUNT(*) FROM lots').fetchone()[0]
results = cursor.execute('SELECT COUNT(*) FROM search_results').fetchone()[0]

print(f"✅ Создано {stats} лотов")
print(f"✅ Создано {results} результатов поиска")
print(f"✅ База данных: goszakup_lots.db")

conn.close()
