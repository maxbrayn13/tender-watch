from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

# Путь к базе данных
DB_PATH = os.getenv('DB_PATH', 'goszakup_lots.db')

def get_db_connection():
    """Создает подключение к базе данных"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    """Главная страница"""
    return render_template('index.html')

@app.route('/api/lots')
def get_lots():
    """API: Получить список лотов с фильтрами и пагинацией"""
    try:
        # Параметры
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
        category = request.args.get('category', '')
        china_suitable = request.args.get('china_suitable', '')
        search = request.args.get('search', '')
        
        offset = (page - 1) * per_page
        
        conn = get_db_connection()
        
        # Базовый запрос
        query = '''
            SELECT 
                l.*,
                COUNT(sr.id) as search_results_count,
                MIN(sr.product_price) as min_market_price,
                CASE 
                    WHEN MIN(sr.product_price) > 0 
                    THEN ROUND(((l.tender_price - MIN(sr.product_price)) / l.tender_price) * 100, 2)
                    ELSE 0 
                END as margin_percent
            FROM lots l
            LEFT JOIN search_results sr ON l.id = sr.lot_id
            WHERE 1=1
        '''
        
        params = []
        
        # Фильтры
        if category:
            query += ' AND l.category = ?'
            params.append(category)
        
        if china_suitable:
            query += ' AND l.suitable_for_china = ?'
            params.append(1 if china_suitable == 'true' else 0)
        
        if search:
            query += ' AND (l.original_name LIKE ? OR l.simplified_name LIKE ?)'
            params.append(f'%{search}%')
            params.append(f'%{search}%')
        
        query += ' GROUP BY l.id ORDER BY l.created_at DESC'
        
        # Получаем общее количество
        count_query = f"SELECT COUNT(DISTINCT l.id) as total FROM lots l WHERE 1=1"
        count_params = []
        if category:
            count_query += ' AND l.category = ?'
            count_params.append(category)
        if china_suitable:
            count_query += ' AND l.suitable_for_china = ?'
            count_params.append(1 if china_suitable == 'true' else 0)
        if search:
            count_query += ' AND (l.original_name LIKE ? OR l.simplified_name LIKE ?)'
            count_params.append(f'%{search}%')
            count_params.append(f'%{search}%')
        
        total = conn.execute(count_query, count_params).fetchone()['total']
        
        # Пагинация
        query += ' LIMIT ? OFFSET ?'
        params.extend([per_page, offset])
        
        lots = conn.execute(query, params).fetchall()
        conn.close()
        
        return jsonify({
            'lots': [dict(lot) for lot in lots],
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': total,
                'pages': (total + per_page - 1) // per_page
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/lot/<int:lot_id>')
def get_lot(lot_id):
    """API: Получить детальную информацию о лоте"""
    try:
        conn = get_db_connection()
        
        # Информация о лоте
        lot = conn.execute('SELECT * FROM lots WHERE id = ?', (lot_id,)).fetchone()
        
        if not lot:
            return jsonify({'error': 'Лот не найден'}), 404
        
        # Результаты поиска
        search_results = conn.execute(
            'SELECT * FROM search_results WHERE lot_id = ? ORDER BY product_price',
            (lot_id,)
        ).fetchall()
        
        conn.close()
        
        return jsonify({
            'lot': dict(lot),
            'search_results': [dict(sr) for sr in search_results]
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats')
def get_stats():
    """API: Получить статистику"""
    try:
        conn = get_db_connection()
        
        stats = {
            'total_lots': conn.execute('SELECT COUNT(*) as count FROM lots').fetchone()['count'],
            'total_products': conn.execute('SELECT COUNT(*) as count FROM lots WHERE is_service = 0').fetchone()['count'],
            'total_services': conn.execute('SELECT COUNT(*) as count FROM lots WHERE is_service = 1').fetchone()['count'],
            'china_suitable': conn.execute('SELECT COUNT(*) as count FROM lots WHERE suitable_for_china = 1').fetchone()['count'],
            'categories': []
        }
        
        # Статистика по категориям
        categories = conn.execute('''
            SELECT category, COUNT(*) as count 
            FROM lots 
            GROUP BY category 
            ORDER BY count DESC
        ''').fetchall()
        
        stats['categories'] = [dict(cat) for cat in categories]
        
        # Статистика по маркетплейсам
        marketplaces = conn.execute('''
            SELECT marketplace, COUNT(*) as count 
            FROM search_results 
            GROUP BY marketplace 
            ORDER BY count DESC
        ''').fetchall()
        
        stats['marketplaces'] = [dict(mp) for mp in marketplaces]
        
        conn.close()
        
        return jsonify(stats)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'database': os.path.exists(DB_PATH)})

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
