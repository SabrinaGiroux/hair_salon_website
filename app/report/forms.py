
from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField, IntegerField
from wtforms.validators import InputRequired, Optional, NumberRange

class NewReport(FlaskForm):
    '''Form for updating/modifying report.'''
    feedback = TextAreaField(
        'username', 
        validators=[InputRequired()]
    )

    rating = IntegerField(
        'rating',
         validators=[InputRequired(), NumberRange(min=1, max=5)]
    )
    
    submit = SubmitField('Submit')

class Report(FlaskForm):
    '''Form for updating/modifying report.'''
    feedback = TextAreaField(
        'username', 
        validators=[InputRequired()]
    )

    rating = IntegerField(
        'rating',
         validators=[InputRequired(), NumberRange(min=1, max=5)]
    )
    
    submit = SubmitField('Save changes')
