
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField, PasswordField, EmailField, TelField
from wtforms.validators import InputRequired, Length, EqualTo, Optional

class RegisterForm(FlaskForm):
    '''Form for registering a new user.'''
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
    
    submit = SubmitField('Sign up')

class LoginForm(FlaskForm):
    '''Form for user login.'''
    username = StringField(
        'username', 
        validators=[InputRequired()]
    )
    
    password = PasswordField(
        'password', 
        validators=[InputRequired()]
	)
    
    submit = SubmitField('Sign in')

class ProfileForm(FlaskForm):
    '''Form for updating user profile.'''    
    fname = StringField(
        "fname",
        validators=[
            InputRequired(),
            Length(min=3, max=15, message="Name must be between 3 and 15 characters")
        ]
    )
    
    lname = StringField(
        "lname",
        validators=[
            InputRequired(),
            Length(min=3, max=15, message="Name must be between 3 and 15 characters")
        ]
    )
    
    email = EmailField(
        'email', 
        validators=[
            InputRequired()
        ]
    )
    
    phone = TelField(
        'phone', 
        validators=[
            InputRequired()
        ]
    )
    
    address = StringField(
        'address', 
        validators=[
            InputRequired()
        ]
    )

    age = IntegerField(
        'age', 
        validators=[
            InputRequired()
        ]
    )
    
    speciality = StringField(
        'speciality', 
        validators=[
            Optional()
        ]
    )
  
  
    submit = SubmitField('Save Changes')