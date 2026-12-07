from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteka.db'
db = SQLAlchemy(app)

class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()
    if Author.query.count() == 0:
        db.session.add_all([
            Author(name='Andrzej Sapkowski'),
            Author(name='Stanisław Lem'),
            Author(name='Olga Tokarczuk')
        ])
        db.session.commit()

# READ - Wyświetlanie listy i wyszukiwanie
@app.route('/')
def index():
    search_query = request.args.get('search', '').strip()
    if search_query:
        authors = Author.query.filter(Author.name.ilike(f'%{search_query}%')).all()
    else:
        authors = Author.query.all()
    return render_template('index.html', authors=authors, search_query=search_query)

# CREATE - Dodawanie nowego autora
@app.route('/add', methods=['POST'])
def add_author():
    name = request.form.get('name', '').strip()
    if name:
        db.session.add(Author(name=name))
        db.session.commit()
    return redirect(url_for('index'))

# UPDATE - Edycja istniejącego autora
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_author(id):
    author = db.session.get(Author, id)
    if not author:
        return redirect(url_for('index'))

    if request.method == 'POST':
        new_name = request.form.get('name', '').strip()
        if new_name:
            author.name = new_name
            db.session.commit()
        return redirect(url_for('index'))

    return render_template('edit.html', author=author)

# DELETE - Usuwanie autora
@app.route('/delete/<int:id>', methods=['POST'])
def delete_author(id):
    author = db.session.get(Author, id)
    if author:
        db.session.delete(author)
        db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)