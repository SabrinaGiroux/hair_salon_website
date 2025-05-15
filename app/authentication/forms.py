
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField, PasswordField, EmailField, TelField, BooleanField
from wtforms.validators import InputRequired, Length, EqualTo, Optional, NumberRange
from flask_wtf.file import FileField, FileAllowed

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

    is_staff = BooleanField(
        'is_staff', 
        default=False, 
        validators=[Optional()]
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
    name = StringField(
        "name",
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
    
    phone_number = TelField(
        'phone_number', 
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
            InputRequired(),
            NumberRange(1,120)
        ]
    )
    
    specialty = StringField(
        'specialty', 
        validators=[
            InputRequired()
        ]
    )

    profile_image = FileField('profile_image', validators=[FileAllowed(["png", "jpeg","jpg"])])
  
    submit = SubmitField('Save Changes')

class ChangePasswordForm(FlaskForm):
    '''Form for password change.'''

    old_password = PasswordField(
        'old_password', 
        validators=[
            InputRequired(),
            Length(min=3, max=20, message="Password must be between 3 and 20 characters")
        ]
    )
    
    new_password = PasswordField(
        'new_password', 
        validators=[
            InputRequired(),
            Length(min=3, max=20, message="Password must be between 3 and 20 characters"),
        ]
    )
    
    new_password_confirm = PasswordField(
        'new_password_confirm', 
        validators=[
            InputRequired(),
            EqualTo('new_password', message='Passwords do not match')
        ]
    )
    
    submit = SubmitField('Confirm password change')