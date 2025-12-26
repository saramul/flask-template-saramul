from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
  return render_template('index.html', 
                         title='Home Page',
                         msg='This is my Message')

@app.route('/user/info')
def info():
  return render_template('info.html',
                         title='Info Page',
                         name='Suriyon Saramul',
                         email='sarasuriuso@gmail.com',
                         mobile='089-826-4844',
                         age=50)

@app.route('/favorite/sports')
def fav_sports():
  sports = ['Football', 'Basketball', 'American Football', 'Baseball', 'Cycling' ]
  title = 'Favorite Sports Page'
  return render_template('favorite_sports.html',
                         title=title,
                         sports=sports)

@app.route('/favorite/foods')
def fav_foods():
  foods = ['Tomyam Koong', 'Papaya Salad', 'PadThai', 'หมูผัดกระเทียมราดข้าว', 'ก๋วยเตี๋ยวต้มยำ']
  title = 'Favorite Foods Page'
  return render_template('favorite_foods.html',
                         title=title,
                         foods=foods)