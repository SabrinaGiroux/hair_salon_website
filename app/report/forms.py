
from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField, RadioField, HiddenField
from wtforms.validators import InputRequired, Optional, NumberRange

class NewReport(FlaskForm):
    '''Form for updating/modifying report.'''
    feedback = TextAreaField(
        'username', 
        validators=[InputRequired()]
    )

    rating = RadioField(
        'rating',
         validators=[InputRequired()],
         choices=[("1", " "), ("2", " "), ("3", " "), ("4", " "), ("5", " ")]
    )

    appointment_id = HiddenField('appointment_id')
    
    submit = SubmitField('Submit report')

class ReportForm(FlaskForm):
    '''Form for updating/modifying report.'''
    feedback = TextAreaField(
        'username', 
        validators=[InputRequired()]
    )

    rating = RadioField(
        'rating',
        validators=[InputRequired()],
        choices=[("1", " "), ("2", " "), ("3", " "), ("4", " "), ("5", " ")]
    )
    
    save = SubmitField('Save changes')
