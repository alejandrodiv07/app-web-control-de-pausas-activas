from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)

# CONFIGURACIÓN DE SEGURIDAD
app.secret_key = 'tu_llave_secreta_super_segura' 

# CREDENCIALES ÚNICAS (Solo estas funcionarán)
USER_MASTER = "admin@bienestarpro.com"
PASS_MASTER = "Tesis2024*"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ejercicios')
def ejercicios():
    # Nota: También podrías proteger esta ruta si quieres que sea privada
    return render_template('ejercicios.html')

# --- SISTEMA DE AUTENTICACIÓN ---

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if email == USER_MASTER and password == PASS_MASTER:
            session['user_active'] = True
            session['user_email'] = email
            return redirect(url_for('perfil'))
        else:
            flash('Acceso denegado. Credenciales incorrectas.', 'danger')
            
    return render_template('login.html')

@app.route('/perfil')
def perfil():
    # Protegemos la ruta: si no hay sesión, al login
    if not session.get('user_active'):
        return redirect(url_for('login'))
    return render_template('perfil.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Has cerrado sesión correctamente.', 'info')
    return redirect(url_for('login'))

if __name__ == '__main__':  
    app.run(debug=True)