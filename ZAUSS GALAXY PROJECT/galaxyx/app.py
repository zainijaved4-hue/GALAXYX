from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'galaxyx-secret-key'

@app.route('/')
def home():
    return render_template('index.html', active='home')

@app.route('/about')
def about():
    return render_template('about.html', active='about')

@app.route('/missions')
def missions():
    return render_template('missions.html', active='missions')

@app.route('/planets')
def planets():
    planets_data = [
        {
            'name': 'Mercury',
            'color': '#b5b5b5',
            'distance': '77M km',
            'temp': '430°C / -180°C',
            'moons': 0,
            'fact': 'Smallest planet, no atmosphere, extreme temperature swings.',
            'size': '4,879 km diameter',
            'emoji': '⚫'
        },
        {
            'name': 'Venus',
            'color': '#e8cda0',
            'distance': '261M km',
            'temp': '465°C avg',
            'moons': 0,
            'fact': 'Hottest planet due to thick CO₂ atmosphere and greenhouse effect.',
            'size': '12,104 km diameter',
            'emoji': '🟡'
        },
        {
            'name': 'Earth',
            'color': '#4fa3e0',
            'distance': '0 km',
            'temp': '15°C avg',
            'moons': 1,
            'fact': 'Only known planet harboring life. 71% covered by water.',
            'size': '12,742 km diameter',
            'emoji': '🔵'
        },
        {
            'name': 'Mars',
            'color': '#c1440e',
            'distance': '225M km',
            'temp': '-60°C avg',
            'moons': 2,
            'fact': 'Home to Olympus Mons, the tallest volcano in the solar system.',
            'size': '6,779 km diameter',
            'emoji': '🔴'
        },
        {
            'name': 'Jupiter',
            'color': '#c88b3a',
            'distance': '779M km',
            'temp': '-110°C avg',
            'moons': 95,
            'fact': 'Largest planet. The Great Red Spot is a storm over 350 years old.',
            'size': '139,820 km diameter',
            'emoji': '🟠'
        },
        {
            'name': 'Saturn',
            'color': '#e4d191',
            'distance': '1.4B km',
            'temp': '-140°C avg',
            'moons': 146,
            'fact': 'Its iconic rings are made of ice and rock. Low enough density to float on water.',
            'size': '116,460 km diameter',
            'emoji': '🪐'
        },
        {
            'name': 'Uranus',
            'color': '#7de8e8',
            'distance': '2.9B km',
            'temp': '-195°C avg',
            'moons': 28,
            'fact': 'Rotates on its side with a 98° axial tilt. Ice giant with methane atmosphere.',
            'size': '50,724 km diameter',
            'emoji': '🔵'
        },
        {
            'name': 'Neptune',
            'color': '#3f54ba',
            'distance': '4.5B km',
            'temp': '-200°C avg',
            'moons': 16,
            'fact': 'Strongest winds in the solar system at over 2,100 km/h.',
            'size': '49,244 km diameter',
            'emoji': '🔵'
        },
    ]
    return render_template('planets.html', active='planets', planets=planets_data)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()
        if name and email and message:
            flash('Message transmitted successfully! We will respond within 48 hours.', 'success')
        else:
            flash('Please fill in all fields before transmitting.', 'error')
        return redirect(url_for('contact'))
    return render_template('contact.html', active='contact')

if __name__ == '__main__':
    app.run(debug=True)
