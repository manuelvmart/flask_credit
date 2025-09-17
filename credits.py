
from datetime import datetime
import sqlite3
from flask import Flask, flash, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key =  '#171'


def get_db_connection():
    """Conexion a la BD"""
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def validate_date(date_str):
    """Validar formato de fecha YYYY-MM-DD"""
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        flash('Fecha inválida. Use formato YYYY-MM-DD')
        return False

def validate_number(value, min_value=None, max_value=None):
    """Validar que un valor sea un número válido"""
    try:
        number = float(value)
        if min_value is not None and number < min_value:
            flash(f'Valor debe ser mayor o igual a {min_value}')
            return False
        if max_value is not None and number > max_value:
            flash(f'Valor debe ser menor o igual a {max_value}')
            return False
        return True
    except ValueError:
        flash('Debe ser un número válido')
        return False

"""Api principal Carga de creditos"""
@app.route("/", methods=['GET', 'POST'])
def credits():
    conn = get_db_connection()
    credit_data = conn.execute('SELECT * FROM credits').fetchall()
    return render_template('credits.html', credits=credit_data)
       
"""Api Eliminar Creditos"""
@app.route('/credits/<int:id>', methods=['DELETE'])
def delete_credit(id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Verificar si existe el crédito
        cursor.execute('SELECT * FROM credits WHERE id = ?', (id,))
        credit = cursor.fetchone()
        
        if not credit:
            return jsonify({
                'success': False,
                'message': 'El crédito no existe'
            })
        
        # Eliminar el crédito
        cursor.execute('DELETE FROM credits WHERE id = ?', (id,))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Crédito eliminado exitosamente'
        })
    except sqlite3.Error as e:
        return jsonify({
            'success': False,
            'message': 'Error al eliminar el crédito'
        })
    
"""Api editar creditos"""
@app.route('/credits/<int:id>', methods=['GET', 'PUT'])
def edit_credit(id):
    if request.method == 'GET':
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, cliente, monto, tasa_interes as tasa, plazo, fecha_otorgamiento as fecha
                FROM credits WHERE id = ?
            ''', (id,))
            
            credit = cursor.fetchone()
            conn.close()
            
            if not credit:
                return jsonify({
                    'success': False,
                    'message': 'Crédito no encontrado'
                })
            
            return jsonify({
                'success': True,
                'data': dict(credit)
            })
        except sqlite3.Error as e:
            return jsonify({
                'success': False,
                'message': 'Error al obtener el crédito'
            })
    
    elif request.method == 'PUT':
        try:
            # Obtener datos del formulario
            form = request.form
            cliente = form['cliente']
            monto = form['monto']
            tasa = form['tasa']
            plazo = form['plazo']
            fecha = form['fecha']
            
            # Validaciones
            form_errors = {}
            
            if not cliente:
                form_errors['cliente'] = 'Cliente requerido'
                
            if not validate_number(monto, min_value=0):
                form_errors['monto'] = 'Debe ser un núm mayor a 0'
                
            if not validate_number(tasa, min_value=0, max_value=100):
                form_errors['tasa'] = 'Debe estar entre 0 y 100'
                
            if not validate_number(plazo, min_value=1):
                form_errors['plazo'] = 'Debe ser mayor a 0'
                
            if not fecha:
                form_errors['fecha'] = 'Fecha requerida'
            elif not validate_date(fecha):
                form_errors['fecha'] = 'Formato de fecha inválido'
            
            if form_errors:
                return jsonify({
                    'success': False,
                    'errors': form_errors
                })
            
            conn = get_db_connection()
            conn.execute('''
                UPDATE credits 
                SET cliente = ?, monto = ?, tasa_interes = ?, plazo = ?, fecha_otorgamiento = ?
                WHERE id = ?
            ''', (cliente, float(monto), float(tasa), int(plazo), fecha, id))
            
            conn.commit()
            conn.close()
            
            return jsonify({
                'success': True,
                'message': 'Crédito actualizado exitosamente'
            })
        except sqlite3.Error as e:
            return jsonify({
                'success': False,
                'message': 'Error al actualizar el crédito'
            })

"""Api creacion de creditos"""
@app.route('/credits', methods=['POST'])
def create_credit():
    try:
        # Obtener datos del formulario
        form = request.form
        cliente = form['cliente']
        monto = form['monto']
        tasa = form['tasa']
        plazo = form['plazo']
        fecha = form['fecha']
        
        # Validaciones
        form_errors = {}
        
        # Validación de cliente
        if not cliente:
            form_errors['cliente'] = 'Cliente requerido'
            
        # Validaciones numéricas
        if not validate_number(monto, min_value=0):
            form_errors['monto'] = 'Debe ser mayor a 0'
        if not validate_number(tasa, min_value=0, max_value=100):
            form_errors['tasa'] = 'Debe estar entre 0 y 100'
        if not validate_number(plazo, min_value=1):
            form_errors['plazo'] = 'Debe ser mayor a 0'
            
        # Validación de fecha
        if not fecha:
            form_errors['fecha'] = 'Fecha requerida'
        elif not validate_date(fecha):
            form_errors['fecha'] = 'Formato de fecha inválido'
            
        # Si hay errores, retornar JSON con los errores
        if form_errors:
            return jsonify({
                'success': False,
                'errors': form_errors
            })
            
        # Insertar en base de datos si todas las validaciones pasaron
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO credits (cliente, monto, tasa_interes, plazo, fecha_otorgamiento)
            VALUES (?, ?, ?, ?, ?)
        ''', (cliente, float(monto), float(tasa), int(plazo), fecha))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Crédito agregado exitosamente'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Error al crear el crédito',
            'error': str(e)
        })
    

"""api obtener estadisticas"""
@app.route('/api/creditos/estadisticas')
def obtener_estadisticas_creditos():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Obtener totales por mes
    cursor.execute('''
        SELECT 
            strftime('%Y-%m', fecha_otorgamiento) as mes,
            COUNT(*) as total
        FROM credits
        GROUP BY strftime('%Y-%m', fecha_otorgamiento)
        ORDER BY mes DESC
        LIMIT 12
    ''')
    datos_mensuales = cursor.fetchall()
    
    # Obtener distribución por cliente
    cursor.execute('''
        SELECT cliente, COUNT(*) as total
        FROM credits
        GROUP BY cliente
        ORDER BY total DESC
        LIMIT 10
    ''')
    datos_clientes = cursor.fetchall()
    
    # Obtener distribución por rango de montos
    cursor.execute('''
    SELECT 
        CASE 
            WHEN monto <= 10000 THEN '0-10,000'
            WHEN monto <= 50000 THEN '10,001-50,000'
            WHEN monto <= 100000 THEN '50,001-100,000'
            ELSE 'Más de 100,000'
        END as rango,
        COUNT(*) as cantidad,
        CASE 
            WHEN monto <= 10000 THEN 1
            WHEN monto <= 50000 THEN 2
            WHEN monto <= 100000 THEN 3
            ELSE 4
        END as orden
    FROM credits
    GROUP BY rango, orden
    ORDER BY orden
''')

    datos_rangos = cursor.fetchall()
    
    conn.close()
    
    return jsonify({
        'meses': [d[0] for d in datos_mensuales],
        'totales': [d[1] for d in datos_mensuales],
        'clientes': [{'nombre': d[0], 'total': d[1]} for d in datos_clientes],
        'rangos': [
    {
        'min': r[0].split('-')[0] if '-' in r[0] else '100,001',
        'max': r[0].split('-')[1] if '-' in r[0] else '∞',
        'cantidad': r[1]
    }
    for r in datos_rangos
]

    })