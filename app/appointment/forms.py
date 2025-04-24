
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField, DateField, TelField, EmailField, TimeField
from wtforms.validators import InputRequired, ReadOnly, Length

class NewAppointment(FlaskForm):
    '''Form for registering a new user.'''
    venue = SelectField(
        "venue",
        choices=[('', "--Select venue--"),("Montreal", "Montreal"), ("Brossard", "Brossard"), ("Laval", "Laval")],
        validators=[InputRequired()]
    )
    
    date = DateField(
        "date",
        validators=[InputRequired()]
	)
    
    time = SelectField(
        "time",
        choices=[('', "--Select time--"),(9, "9:00"), (10, "10:00"), (11, "11:00"), (12, "12:00"), (13, "13:00"), (14, "14:00"), (15, "15:00"), (16, "16:00"), (17, "17:00"), (18, "18:00")],
        validators=[InputRequired()]
	)
    
    hairdressers = SelectField(
        "hairdressers",
        choices=[('', "--Select hairdresser--"),("Mike", "Mike"), ("Sarah", "Sarah"), ("Emma", "Emma")],
        validators=[InputRequired()]
    )
    
    services = SelectField(
        "services",
        choices=[('', "--Select service--"),("haircut", "Haircut and Styling"), ("pedicure", "Pedicure"), ("manicure", "Manicure"), ("colour", "Colour and styling"), ("treatment", "Hair treatment")],
        validators=[InputRequired()]
    )
    
    price = StringField(
        "price",
        validators=[ReadOnly()]
    )
    
    
    submit = SubmitField('Book Appointment')

class Appointment(FlaskForm):
    '''Form for registering a new user.'''
    client_fname = StringField(
        "client_fname",
        validators=[
            InputRequired(),
            Length(min=3, max=15, message="Name must be between 3 and 15 characters")
        ]
    )
    
    client_lname = StringField(
        "client_lname",
        validators=[
            InputRequired(),
            Length(min=3, max=15, message="Name must be between 3 and 15 characters")
        ]
    )
    
    client_phone = TelField(
        "client_phone",
        validators=[InputRequired()]
    )
    
    client_email = EmailField(
        "client_email",
        validators=[InputRequired()]
    )
    
    date = DateField(
        "date",
        validators=[InputRequired()]
	)
    
    time = TimeField(
        "time",
        validators=[InputRequired()]
	)
    
    duration = StringField(
        "duration",
        validators=[ReadOnly(), InputRequired() ]
	)
    
    service = SelectField(
        "service",
        choices=[('', "--Select service--"),("haircut", "Haircut and Styling"), ("pedicure", "Pedicure"), ("manicure", "Manicure"), ("colour", "Colour and styling"), ("treatment", "Hair treatment")],
        validators=[InputRequired()]
    )
    
    hairdresser = SelectField(
        "hairdresser",
        choices=[('', "--Select hairdresser--"),("Mike", "Mike"), ("Sarah", "Sarah"), ("Emma", "Emma")],
        validators=[InputRequired()]
    )
    
    created = StringField(
        "created",
        validators=[ReadOnly()]
    )
    
    updated = StringField(
        "updated",
        validators=[ReadOnly()]
    )
    
    save = SubmitField('Save Changes')

    delete = SubmitField('Delete appointment')
