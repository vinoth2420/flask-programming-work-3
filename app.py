from flask import Flask,render_template,request
from flask_wtf import Form
from wtforms import StringField,SubmitField,PasswordField
from wtforms.validators import InputRequired


FAI=Flask(__name__)

@FAI.route('/htmlform',methods=['GET','POST'])
def htmlform():
    if request.method=='POST':
        name=request.form['name']
        password=request.form['password']
        return render_template('htmlform.html',name=name,password=password)
    return render_template('htmlform.html')

class WebForm(Form):
    name=StringField('Name',validators=[InputRequired()])
    password=PasswordField('Password',validators=[InputRequired()])
    submit=SubmitField('Submit')

@FAI.route('/webform',methods=['GET','POST'])
def webform():
    form=WebForm()
    if form.validate():
        name=form.name.data
        password=form.password.data
        return render_template('webform.html',form=form,name=name,password=password)
    return render_template('webform.html',form=form)


if __name__=='__main__':
    FAI.run(debug=True)
