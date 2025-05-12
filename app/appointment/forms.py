
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField, DateField, TelField, EmailField, TimeField, FieldList, BooleanField
from wtforms.validators import InputRequired, ReadOnly, Length, Optional

class NewAppointmentStaff(FlaskForm):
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
    
    client = StringField(
        "client",
        validators=[InputRequired()]
    )
    
    hair_styling_short = BooleanField("Hair styling (short hair)")
    hair_styling_long = BooleanField("Hair styling (long hair)")
    haircut_long = BooleanField("Haircut (long hair)")
    haircut_short = BooleanField("Haircut (short hair)")
    hair_coloring_long = BooleanField("Hair coloring (long hair)")
    hair_coloring_short = BooleanField("Hair coloring (short hair)")
    highlights_long = BooleanField("Highlights (long hair)")
    highlights_short = BooleanField("Highlights (short hair)")
    scalp_massage = BooleanField("Scalp massage")
    hair_wash = BooleanField("Hair wash")
    manicure = BooleanField("Manicure")
    pedicure = BooleanField("Pedicure")

    price = StringField(
        "price",
        validators=[ReadOnly()]
    )
    
    submit = SubmitField('Book Appointment')

class NewAppointmentClient(FlaskForm):
    '''Form for registering a new user.'''
    def __init__(self, specialists=None):
        super(NewAppointmentClient, self).__init__()
        self.specialists.choices = [('', "--Select specialist--")]
        if specialists:
            # If get_all_specialists() returns a list of names:
            self.specialists.choices.extend([(name, name) for name in specialists])
    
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
        validators=[InputRequired()]
    )
    
    services = SelectField(
        "services",
        choices=[("haircut", "Haircut and Styling"), ("pedicure", "Pedicure"), ("manicure", "Manicure"), ("colour", "Colour and styling"), ("treatment", "Hair treatment")],
        validators=[InputRequired()]
    )
    
    price = StringField(
        "price",
        validators=[ReadOnly()]
    )

    hair_styling_short = BooleanField("Hair styling (short hair)")
    hair_styling_long = BooleanField("Hair styling (long hair)")
    haircut_long = BooleanField("Haircut (long hair)")
    haircut_short = BooleanField("Haircut (short hair)")
    hair_coloring_long = BooleanField("Hair coloring (long hair)")
    hair_coloring_short = BooleanField("Hair coloring (short hair)")
    highlights_long = BooleanField("Highlights (long hair)")
    highlights_short = BooleanField("Highlights (short hair)")
    scalp_massage = BooleanField("Scalp massage")
    hair_wash = BooleanField("Hair wash")
    manicure = BooleanField("Manicure")
    pedicure = BooleanField("Pedicure")
    
    
    submit = SubmitField('Book Appointment')

class NewAppointmentAdmin(FlaskForm):
    '''Form for registering a new user.'''
    def __init__(self, specialists=None):
        super(NewAppointmentClient, self).__init__()
        self.specialists.choices = [('', "--Select specialist--")]
        if specialists:
            # If get_all_specialists() returns a list of names:
            self.specialists.choices.extend([(name, name) for name in specialists])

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

    hair_styling_short = BooleanField("Hair styling (short hair)")
    hair_styling_long = BooleanField("Hair styling (long hair)")
    haircut_long = BooleanField("Haircut (long hair)")
    haircut_short = BooleanField("Haircut (short hair)")
    hair_coloring_long = BooleanField("Hair coloring (long hair)")
    hair_coloring_short = BooleanField("Hair coloring (short hair)")
    highlights_long = BooleanField("Highlights (long hair)")
    highlights_short = BooleanField("Highlights (short hair)")
    scalp_massage = BooleanField("Scalp massage")
    hair_wash = BooleanField("Hair wash")
    manicure = BooleanField("Manicure")
    pedicure = BooleanField("Pedicure")
    
    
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
    
    save = SubmitField('Save Changes')

    delete = SubmitField('Delete appointment')

class AppointmentFormOtherMember(FlaskForm):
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
        validators=[
            InputRequired(),
            ReadOnly()
        ]
	)
    
    start_time = TimeField(
        "start_time",
        validators=[
            InputRequired(),
            ReadOnly()
        ]
	)
    
    duration = StringField(
        "duration",
        validators=[
            InputRequired(),
            ReadOnly()
        ]
	)


class DeleteService(FlaskForm):
    delete = SubmitField('Yes, Delete service')

class AddService(FlaskForm):
    services = SelectField(
        'service',
        choices=[
            ('', "-- Select service --"),
            (0, "Hair styling (short hair)"),
            (1, "Hair styling (long hair)"),
            (2, "Haircut (long hair)"),
            (3, "Haircut (short hair)"),
            (4, "Hair coloring (long hair)"),
            (5, "Hair coloring (short hair)"),
            (6, "Highlights (long hair)"),
            (7, "Highlights (short hair)"),
            (8, "Scalp massage"),
            (9, "Hair wash"),
            (10, "Manicure"),
            (11, "Pedicure")
        ],
        validators=[InputRequired()]
    )
    add = SubmitField('Add service')
