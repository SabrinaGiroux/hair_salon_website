
from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField, RadioField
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
    
    submit = SubmitField('Submit')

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
    
    submit = SubmitField('Save changes')
    delete = SubmitField('Delete report')
