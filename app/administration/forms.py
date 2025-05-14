
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, EmailField, SelectField
from wtforms.validators import InputRequired, Length, EqualTo

## This is directly copied from administration, however this has a user type field since
## it is used by an admin to create a new user
class CreateUserForm(FlaskForm):
    '''Form for creating a new user.'''

    user_type_super = SelectField(
        validators=[InputRequired()],
        choices=[("client"), ("staff"), ("admin_user"), ("admin_appoint"), ("admin_super")]
    )

    user_type_limited = SelectField(
        validators=[InputRequired()],
        choices=[("client"), ("staff")]
    )


    username = StringField(
        'username', 
        validators=[
            InputRequired(),
            Length(min=3, max=20, message="Username must be between 3 and 20 characters")
        ]
    )
    
    email = EmailField(
        'email', 
        validators=[
            InputRequired()
        ]
    )
    
    password = PasswordField(
        'password', 
        validators=[
            InputRequired(),
            Length(min=3, max=20, message="Password must be between 3 and 20 characters")
        ]
    )
    
    password_confirm = PasswordField(
        'password_confirm', 
        validators=[
            InputRequired(),
            EqualTo('password', message='Passwords do not match')
        ]
    )
    
    submit = SubmitField('Create user')