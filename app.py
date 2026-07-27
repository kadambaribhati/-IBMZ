import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "ibm_z_summit_2026_secret_key"

DATABASE = 'database.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS volunteers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                role TEXT NOT NULL,
                shift TEXT NOT NULL,
                status TEXT DEFAULT 'Assigned'
            )
        ''')
        conn.commit()

init_db()

@app.route('/')
def index():
    conn = get_db()
    volunteers = conn.execute('SELECT * FROM volunteers').fetchall()
    
    total = len(volunteers)
    checked_in = len([v for v in volunteers if v['status'] == 'Checked-In'])
    
    conn.close()
    return render_template('index.html', volunteers=volunteers, total=total, checked_in=checked_in)

@app.route('/add', methods=['POST'])
def add_volunteer():
    name = request.form['name']
    email = request.form['email']
    role = request.form['role']
    shift = request.form['shift']

    try:
        conn = get_db()
        conn.execute(
            'INSERT INTO volunteers (name, email, role, shift) VALUES (?, ?, ?, ?)',
            (name, email, role, shift)
        )
        conn.commit()
        conn.close()
        flash('Volunteer added successfully!', 'success')
    except sqlite3.IntegrityError:
        flash('Error: Email already exists!', 'danger')

    return redirect(url_for('index'))

@app.route('/checkin/<int:volunteer_id>')
def checkin_volunteer(volunteer_id):
    conn = get_db()
    conn.execute('UPDATE volunteers SET status = ? WHERE id = ?', ('Checked-In', volunteer_id))
    conn.commit()
    conn.close()
    flash('Volunteer status updated to Checked-In!', 'info')
    return redirect(url_for('index'))

@app.route('/delete/<int:volunteer_id>')
def delete_volunteer(volunteer_id):
    conn = get_db()
    conn.execute('DELETE FROM volunteers WHERE id = ?', (volunteer_id,))
    conn.commit()
    conn.close()
    flash('Volunteer removed.', 'warning')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
