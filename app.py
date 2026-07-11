from flask import Flask, render_template, request, redirect, session
import requests
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
app = Flask(__name__)
app.secret_key="6b7f92a1c4e3d5f890b2c1a4e7f3d6b8"
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search",methods=["POST","GET"])
def search_page():
    if request.method=="POST":
        dasearch=request.form.get("game_name")
        api_url=f"https://api.rawg.io/api/games?key=99fc8a185e8f401da5bca2ab456f423f&search={dasearch}"
        response=requests.get(api_url)
        data=response.json()
        return render_template("search.html", games=data["results"])

    return render_template("search.html")

@app.route("/gamelist", methods=['POST'])
def add_game():
    if request.method=="POST":
        game_add=request.form.get("game_name")
        img=request.form.get("game_img")
        dauser_id=session.get("user_id")
        connection=sqlite3.connect("backlog.db")
        cursor=connection.cursor()
        cursor.execute(
            "INSERT INTO GAMES (user_id,picture,title,status,score,notes) VALUES (?,?,?,?,?,?)", (dauser_id,img,game_add, 'Backlog',None,'')
            )
        connection.commit()
        connection.close()
        return  redirect("/search")
    
@app.route("/gamelist", methods=['GET'])
def show_games():
    connection=sqlite3.connect('backlog.db')
    cursor=connection.cursor()
    dauser_id=session.get("user_id")
    if not dauser_id:
        return redirect("/register")
    
    sort_by=request.args.get('sort')
    query="SELECT picture,title,status,score,notes FROM games WHERE user_id=?"

    if sort_by=='score':
        query+=' ORDER BY score DESC'
    elif sort_by=='status':
        query+=' ORDER BY status ASC'

    cursor.execute(
        query, (dauser_id,)
    )
    game_variable=cursor.fetchall()

    connection.close()
    return render_template('gamelist.html', games=game_variable)

@app.route('/update',methods=['POST'])
def update_game():
    if request.method=='POST':
        game_title=request.form.get("game")
        score=request.form.get('score')
        status=request.form.get('status')
        notes=request.form.get('notes')
        dauser_id=session.get("user_id")

        connection=sqlite3.connect('backlog.db')

        try:
            cursor=connection.cursor()

            cursor.execute(
                '''UPDATE games
                SET status=?, score=?, notes=?
                WHERE title=? AND user_id=?''',
                (status,score,notes,game_title,dauser_id)
            )
            connection.commit()
        finally:
            connection.close()

        return redirect('/gamelist')

@app.route("/register", methods=["POST","GET"])
def register():
    if request.method=="POST":
        username=request.form.get("username")
        password=request.form.get("password")
        password_hash=generate_password_hash(password)

        connection=sqlite3.connect('backlog.db')
        cursor=connection.cursor()
        
        error_message=None
        try:
            cursor.execute(
                "INSERT INTO users (username,password_hash) VALUES (?,?)", (username,password_hash)
            )
            connection.commit()
            print('SUCCESS')

            return redirect('/login')
        except sqlite3.IntegrityError:
            error_message='Username taken'
        finally:
            connection.close()

        if error_message:
            return render_template('register.html',error=error_message)
    return render_template('register.html')
@app.route("/login", methods=["POST","GET"])
def login():
    if request.method=="POST":
        username=request.form.get("username")
        password=request.form.get("password")

        connection=sqlite3.connect('backlog.db')
        connection.row_factory=sqlite3.Row
        cursor=connection.cursor()

        cursor.execute(
            'SELECT * FROM users WHERE username=?', (username,)
        )
        user=cursor.fetchone()

        connection.close()

        if user is not None:
            if check_password_hash(user['password_hash'],password):
                session["user_id"]=user["id"]
                return redirect('/gamelist')
            else:
                print("wrong password")
    return render_template("register.html")
@app.route("/logout")
def logout():
    session.clear()
    return redirect('/register')
if __name__ == "__main__":
    app.run(debug=True)
