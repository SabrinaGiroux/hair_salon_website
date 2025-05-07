
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField, DateField, TelField, EmailField, TimeField
from wtforms.validators import InputRequired, ReadOnly, Length

class NewAppointment(FlaskForm):
    '''Form for registering a new user.'''
    date = DateField(
        "date",
        validators=[InputRequired()]
	)
    
    time = SelectField(
        "time",
        choices=[('', "--Select time--"),(9, "9:00"), (10, "10:00"), (11, "11:00"), (12, "12:00"), (13, "13:00"), (14, "14:00"), (15, "15:00"), (16, "16:00"), (17, "17:00"), (18, "18:00")],
        validators=[InputRequired()]
	)
    
    specialists = SelectField(
        "specialists",
        choices=[('', "--Select specialist--"),("Mike", "Mike"), ("Sarah", "Sarah"), ("Emma", "Emma")],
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

class AppointmentForm(FlaskForm):
    '''Form for modifying an appointment.'''
    client_name = StringField(
        "client_name",
        validators=[
            InputRequired(),
            ReadOnly()
        ]
    )

    staff_name = StringField(
        "staff_name",
        validators=[
            InputRequired(),
            ReadOnly()
        ]
    )
    
    date = DateField(
        "date",
        validators=[InputRequired()]
	)
    
    start_time = TimeField(
        "start_time",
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
    
    updated = StringField(
        "updated",
        validators=[ReadOnly()]
    )
    
    save = SubmitField('Save Changes')

    delete = SubmitField('Delete appointment')
