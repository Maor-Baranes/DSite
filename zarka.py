from flask import Flask, render_template, request, url_for, jsonify
from flask_cors import CORS, cross_origin
from flask_mail import Mail, Message

#render_template
#import re
app = Flask('flasc', template_folder='/home/mvis8q83dweh/Flask/templates', static_folder='/home/mvis8q83dweh/Flask/static')
CORS(app)
cross_origin()
application = app
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465  # Or 465 for SSL
app.config['MAIL_USE_SSL'] = True # Or MAIL_USE_SSL = True
app.config['MAIL_USERNAME'] = 'michaelzark123@gmail.com'
app.config['MAIL_PASSWORD'] = 'your_app_password' # Get from Google Account
app.config['MAIL_DEFAULT_SENDER'] = 'michaelzark123@gmail.com'
mail = Mail(app)
@app.route('/')
def home():
    title = 'Zarka'
    return render_template('index.htm', title=title)

@app.route("/data")
def get_data_manual():
    response = jsonify({"message": "Manual CORS handling"})
    response.headers.add("Access-Control-Allow-Origin", "*") # Allow all origins
    # Or specify a particular origin:
    # response.headers.add("Access-Control-Allow-Origin", "http://localhost:3000")
    return response


@app.route('/Bio')
def Bio():
    title = 'Bio'
    return render_template('Bio.htm', title=title)
@app.route('/Shows')
def LiveShows():
    title = 'Shows'
    return render_template('Shows.htm', title=title)
@app.route('/Mail', methods=['GET', 'POST'])
def Mail():
    title = 'Mail'
    if request.method == 'POST':
            user_name = request.form['name']
            user_email = request.form['email']
            subject = request.form['subject']
            message = request.form['message']

            msg = Message(subject=f"Contact from {user_name}: {subject}",
                          sender=app.config['MAIL_USERNAME'],
                          recipients=[app.config['MAIL_USERNAME']]) # Send to yourself
            msg.body = f"Name: {user_name}\nEmail: {user_email}\n\nMessage:\n{message}"

            try:
                mail.send(msg)
                return "Email sent successfully!"
            except Exception as e:
                return f"Error sending email: {str(e)}"
    return render_template('Mail.htm', title=title)
@app.route('/music')
def Music():
    title = 'music'
    return render_template('Music.htm', title=title)
@app.route('/live')
def Live():
    title = 'live'
    return render_template('Live.htm', title=title) 
if __name__ == '__main__':
        app.run(debug=True)
    

      
