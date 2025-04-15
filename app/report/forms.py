from flask_wtf import FlaskForm
from wtforms import TextAreaField, IntegerField, SubmitField

class ReportForm(FlaskForm):
    feedback = TextAreaField("feedback"),
    rating = IntegerField("rating")
    submit = SubmitField()


    