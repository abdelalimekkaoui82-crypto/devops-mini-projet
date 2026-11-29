from flask import Flask, request, redirect, render_template_string
import csv
import os

app = Flask(__name__)
CSV_FILE = 'contacts.csv'

if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'nom', 'prenom', 'telephone', 'email'])

HTML = """
<!DOCTYPE html>
<html>
<head><title>Annuaire</title></head>
<body>
    <h1>Annuaire de Contacts</h1>
    <form action="/ajouter" method="POST">
        Nom: <input type="text" name="nom" required>
        Prenom: <input type="text" name="prenom" required>
        Tel: <input type="text" name="telephone" required>
        Email: <input type="email" name="email" required>
        <button type="submit">Ajouter</button>
    </form>
    <ul>
    {% for c in contacts %}
        <li>{{ c.nom }} {{ c.prenom }} - {{ c.telephone }} - {{ c.email }} 
            <a href="/supprimer/{{ c.id }}">Supprimer</a>
        </li>
    {% endfor %}
    </ul>
</body>
</html>
"""

def lire_contacts():
    contacts = []
    with open(CSV_FILE, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            contacts.append(row)
    return contacts

@app.route('/')
def index():
    return render_template_string(HTML, contacts=lire_contacts())

@app.route('/ajouter', methods=['POST'])
def ajouter():
    nom = request.form['nom']
    prenom = request.form['prenom']
    telephone = request.form['telephone']
    email = request.form['email']
    contacts = lire_contacts()
    new_id = str(len(contacts) + 1)
    with open(CSV_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([new_id, nom, prenom, telephone, email])
    return redirect('/')

@app.route('/supprimer/<id>')
def supprimer(id):
    contacts = lire_contacts()
    contacts = [c for c in contacts if c['id'] != id]
    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'nom', 'prenom', 'telephone', 'email'])
        for c in contacts:
            writer.writerow([c['id'], c['nom'], c['prenom'], c['telephone'], c['email']])
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
