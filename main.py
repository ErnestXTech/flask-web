

from flask import (
    Flask,
    render_template,
    redirect,
    url_for,
    flash
)

from forms import RegisterForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'register'


@app.route('/')
def home():
    return 'Welcome to home page'


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        name = form.Full_name.data
        email = form.Email.data
        course = form.course.data

        print('student Name:', name)
        print('student Email:', email)
        print('student course:', course)

        flash('Thank you for registering', 'success')
        return redirect(url_for('success'))

    return render_template('register.html', form=form)


@app.route('/success')
def success():
    return render_template('success.html')


if __name__ == '__main__':
    app.run(debug=True)

