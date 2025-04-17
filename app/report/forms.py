from flask_wtf import FlaskForm
from wtforms import TextAreaField, RadioField, SubmitField
from wtforms.validators import Length

class ReportForm(FlaskForm):
    feedback = TextAreaField("feedback", validators=[Length(0,255)])
    rating = RadioField("rating", choices=[("1", "1"), ("2", "2"), ("3", "3"), ("4", "4"), ("5", "5")])
    submit = SubmitField()


    