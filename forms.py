


from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    SelectField,
    EmailField
)
from wtforms.validators import (
    DataRequired,
    Length,
    Email,
    EqualTo
)


class RegisterForm(FlaskForm):

    Full_name = StringField(
        'Full name',
        validators=[DataRequired(), Length(min=2, max=100)]
    )

    Email = EmailField(
        'Email',
        validators=[DataRequired(), Email()]
    )

    password = PasswordField(
        'Password',
        validators=[DataRequired(), Length(min=8, max=100)]
    )

    password_confirmation = PasswordField(
        'Confirm Password',
        validators=[
            DataRequired(),
            EqualTo('password', message='Passwords must match')
        ]
    )

    course = SelectField(
        'Course',
        choices=[
            ('python', 'Python'),
            ('java', 'Java'),
            ('css', 'CSS'),
            ('sql', 'SQL')
        ],
        validators=[DataRequired()]
    )

    submit = SubmitField('Register Student')


